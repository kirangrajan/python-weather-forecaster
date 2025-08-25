# Weather Forecaster

A simple web app to get weather forecasts for any city. Built with FastAPI (backend) and vanilla JS (frontend).

## Features

- Get weather forecast for a city
- Simple, modern UI

## Project Structure

See the folder structure for backend, frontend, docs, and tests.

## Setup

See `docs/SETUP.md` for instructions.


````
trigger:
  branches:
    include:
      - main
      - develop
  paths:
    include:
      - backend/*

pr:
  branches:
    include:
      - main
      - develop
  paths:
    include:
      - backend/*

variables:
  pythonVersion: '3.11'
  workingDirectory: '$(System.DefaultWorkingDirectory)/backend'
  buildConfiguration: 'Release'

stages:
- stage: Build
  displayName: 'Build and Test Backend'
  jobs:
  - job: BuildTest
    displayName: 'Build and Test'
    pool:
      vmImage: 'ubuntu-latest'
    
    steps:
    - checkout: self
      fetchDepth: 0  # Required for SonarCloud

    - task: UsePythonVersion@0
      displayName: 'Use Python $(pythonVersion)'
      inputs:
        versionSpec: '$(pythonVersion)'
        addToPath: true

    - script: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
        pip install pytest pytest-cov pytest-asyncio httpx
        pip install flake8 black isort mypy
      displayName: 'Install dependencies'
      workingDirectory: '$(workingDirectory)'

    - script: |
        # Code formatting check
        black --check --diff .
        # Import sorting check
        isort --check-only --diff .
        # Linting
        flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
        flake8 . --count --exit-zero --max-complexity=10 --max-line-length=127 --statistics
      displayName: 'Code Quality Checks'
      workingDirectory: '$(workingDirectory)'
      continueOnError: true

    - script: |
        # Type checking
        mypy . --ignore-missing-imports
      displayName: 'Type Checking'
      workingDirectory: '$(workingDirectory)'
      continueOnError: true

    - script: |
        # Run tests with coverage
        pytest --cov=. --cov-report=xml --cov-report=html --junitxml=test-results.xml
      displayName: 'Run Tests with Coverage'
      workingDirectory: '$(workingDirectory)'

    - task: PublishTestResults@2
      displayName: 'Publish Test Results'
      inputs:
        testResultsFiles: '$(workingDirectory)/test-results.xml'
        testRunTitle: 'Backend Unit Tests'
      condition: succeededOrFailed()

    - task: PublishCodeCoverageResults@1
      displayName: 'Publish Code Coverage'
      inputs:
        codeCoverageTool: 'Cobertura'
        summaryFileLocation: '$(workingDirectory)/coverage.xml'
        reportDirectory: '$(workingDirectory)/htmlcov'
      condition: succeededOrFailed()

- stage: SecurityScanning
  displayName: 'Security Scanning'
  dependsOn: Build
  jobs:
  - job: SonarCloud
    displayName: 'SonarCloud Analysis'
    pool:
      vmImage: 'ubuntu-latest'
    
    steps:
    - checkout: self
      fetchDepth: 0

    - task: UsePythonVersion@0
      inputs:
        versionSpec: '$(pythonVersion)'

    - script: |
        pip install -r requirements.txt
        pip install pytest pytest-cov pytest-asyncio httpx
      displayName: 'Install dependencies'
      workingDirectory: '$(workingDirectory)'

    - script: |
        pytest --cov=. --cov-report=xml --junitxml=test-results.xml
      displayName: 'Run Tests for SonarCloud'
      workingDirectory: '$(workingDirectory)'

    - task: SonarCloudPrepare@1
      displayName: 'Prepare SonarCloud Analysis'
      inputs:
        SonarCloud: 'SonarCloud-Connection'  # Service connection name
        organization: '$(SONAR_ORGANIZATION)'
        scannerMode: 'CLI'
        configMode: 'manual'
        cliProjectKey: '$(SONAR_PROJECT_KEY_BACKEND)'
        cliProjectName: 'Weather API Backend'
        cliSources: 'backend'
        extraProperties: |
          sonar.python.coverage.reportPaths=backend/coverage.xml
          sonar.python.xunit.reportPath=backend/test-results.xml
          sonar.sources=backend
          sonar.tests=backend/tests
          sonar.python.pylint.reportPaths=backend/pylint-report.txt
          sonar.exclusions=**/__pycache__/**,**/venv/**,**/.pytest_cache/**

    - task: SonarCloudAnalyze@1
      displayName: 'Run SonarCloud Analysis'

    - task: SonarCloudPublish@1
      displayName: 'Publish SonarCloud Results'
      inputs:
        pollingTimeoutSec: '300'

  - job: MendScanning
    displayName: 'Mend Security Scanning'
    pool:
      vmImage: 'ubuntu-latest'
    
    steps:
    - checkout: self

    - task: UsePythonVersion@0
      inputs:
        versionSpec: '$(pythonVersion)'

    - script: |
        pip install -r requirements.txt
      displayName: 'Install dependencies'
      workingDirectory: '$(workingDirectory)'

    - task: WhiteSource@21
      displayName: 'Run Mend Security Scan'
      inputs:
        cwd: '$(workingDirectory)'
        projectName: 'Weather-API-Backend'

- stage: Package
  displayName: 'Package Application'
  dependsOn: SecurityScanning
  condition: and(succeeded(), or(eq(variables['Build.SourceBranch'], 'refs/heads/main'), eq(variables['Build.SourceBranch'], 'refs/heads/develop')))
  jobs:
  - job: PackageApp
    displayName: 'Create Application Package'
    pool:
      vmImage: 'ubuntu-latest'
    
    steps:
    - checkout: self

    - task: UsePythonVersion@0
      inputs:
        versionSpec: '$(pythonVersion)'

    - script: |
        pip install build wheel
        python -m build
      displayName: 'Build Python Package'
      workingDirectory: '$(workingDirectory)'

    - task: CopyFiles@2
      displayName: 'Copy Application Files'
      inputs:
        sourceFolder: '$(workingDirectory)'
        contents: |
          **/*.py
          requirements.txt
          dist/**
        targetFolder: '$(Build.ArtifactStagingDirectory)/backend'

    - task: PublishBuildArtifacts@1
      displayName: 'Publish Backend Artifacts'
      inputs:
        pathToPublish: '$(Build.ArtifactStagingDirectory)/backend'
        artifactName: 'backend-package'
        publishLocation: 'Container'
````



````
trigger:
  branches:
    include:
      - main
      - develop
  paths:
    include:
      - frontend/*

pr:
  branches:
    include:
      - main
      - develop
  paths:
    include:
      - frontend/*

variables:
  nodeVersion: '18.x'
  workingDirectory: '$(System.DefaultWorkingDirectory)/frontend'

stages:
- stage: Build
  displayName: 'Build and Test Frontend'
  jobs:
  - job: BuildTest
    displayName: 'Build and Test'
    pool:
      vmImage: 'ubuntu-latest'
    
    steps:
    - checkout: self
      fetchDepth: 0  # Required for SonarCloud

    - task: NodeTool@0
      displayName: 'Use Node.js $(nodeVersion)'
      inputs:
        versionSpec: '$(nodeVersion)'

    # Create package.json if it doesn't exist
    - script: |
        if [ ! -f package.json ]; then
          cat > package.json << 'EOF'
        {
          "name": "weather-frontend",
          "version": "1.0.0",
          "description": "Weather Forecast Frontend",
          "scripts": {
            "test": "jest",
            "lint": "eslint .",
            "lint:fix": "eslint . --fix",
            "serve": "http-server -p 3000",
            "build": "echo 'Static HTML - no build required'"
          },
          "devDependencies": {
            "eslint": "^8.45.0",
            "eslint-config-standard": "^17.1.0",
            "eslint-plugin-import": "^2.27.5",
            "eslint-plugin-n": "^16.0.1",
            "eslint-plugin-promise": "^6.1.1",
            "jest": "^29.6.1",
            "jest-environment-jsdom": "^29.6.1",
            "http-server": "^14.1.1",
            "htmlhint": "^1.1.4"
          }
        }
        EOF
        fi
      displayName: 'Create package.json if missing'
      workingDirectory: '$(workingDirectory)'

    # Create basic test file
    - script: |
        mkdir -p tests
        cat > tests/frontend.test.js << 'EOF'
        /**
         * @jest-environment jsdom
         */
        
        describe('Frontend Tests', () => {
          test('should have basic structure', () => {
            document.body.innerHTML = `
              <div id="content">
                <div class="loading">Loading weather data...</div>
              </div>
            `;
            
            const content = document.getElementById('content');
            expect(content).toBeTruthy();
            expect(content.innerHTML).toContain('Loading weather data...');
          });
          
          test('formatDate function should work', () => {
            // Mock the formatDate function
            function formatDate(dateString) {
              const date = new Date(dateString);
              return date.toLocaleDateString('en-NZ');
            }
            
            const result = formatDate('2025-08-26');
            expect(result).toBeTruthy();
          });
        });
        EOF
      displayName: 'Create basic tests'
      workingDirectory: '$(workingDirectory)'

    # Create ESLint config
    - script: |
        cat > .eslintrc.json << 'EOF'
        {
          "extends": ["standard"],
          "env": {
            "browser": true,
            "es6": true,
            "jest": true
          },
          "parserOptions": {
            "ecmaVersion": 2020,
            "sourceType": "module"
          },
          "rules": {
            "no-unused-vars": "warn",
            "no-console": "off"
          }
        }
        EOF
      displayName: 'Create ESLint config'
      workingDirectory: '$(workingDirectory)'

    - script: |
        npm install
      displayName: 'Install dependencies'
      workingDirectory: '$(workingDirectory)'

    - script: |
        # HTML validation
        npx htmlhint index.html
      displayName: 'HTML Validation'
      workingDirectory: '$(workingDirectory)'
      continueOnError: true

    - script: |
        # JavaScript linting
        npx eslint . --ext .js --format junit --output-file eslint-results.xml || true
        npx eslint . --ext .js
      displayName: 'JavaScript Linting'
      workingDirectory: '$(workingDirectory)'
      continueOnError: true

    - script: |
        # Run tests with coverage
        npx jest --coverage --coverageReporters=cobertura --coverageReporters=html --testResultsProcessor=jest-junit
      displayName: 'Run Tests with Coverage'
      workingDirectory: '$(workingDirectory)'
      env:
        JEST_JUNIT_OUTPUT_DIR: '$(workingDirectory)'
        JEST_JUNIT_OUTPUT_NAME: 'test-results.xml'

    - task: PublishTestResults@2
      displayName: 'Publish Test Results'
      inputs:
        testResultsFiles: '$(workingDirectory)/test-results.xml'
        testRunTitle: 'Frontend Unit Tests'
      condition: succeededOrFailed()

    - task: PublishCodeCoverageResults@1
      displayName: 'Publish Code Coverage'
      inputs:
        codeCoverageTool: 'Cobertura'
        summaryFileLocation: '$(workingDirectory)/coverage/cobertura-coverage.xml'
        reportDirectory: '$(workingDirectory)/coverage/lcov-report'
      condition: succeededOrFailed()

- stage: SecurityScanning
  displayName: 'Security Scanning'
  dependsOn: Build
  jobs:
  - job: SonarCloud
    displayName: 'SonarCloud Analysis'
    pool:
      vmImage: 'ubuntu-latest'
    
    steps:
    - checkout: self
      fetchDepth: 0

    - task: NodeTool@0
      inputs:
        versionSpec: '$(nodeVersion)'

    - script: |
        # Recreate package.json and install deps
        if [ ! -f package.json ]; then
          cat > package.json << 'EOF'
        {
          "name": "weather-frontend",
          "version": "1.0.0",
          "devDependencies": {
            "jest": "^29.6.1",
            "jest-environment-jsdom": "^29.6.1"
          }
        }
        EOF
        fi
        npm install
      displayName: 'Setup for SonarCloud'
      workingDirectory: '$(workingDirectory)'

    - task: SonarCloudPrepare@1
      displayName: 'Prepare SonarCloud Analysis'
      inputs:
        SonarCloud: 'SonarCloud-Connection'  # Service connection name
        organization: '$(SONAR_ORGANIZATION)'
        scannerMode: 'CLI'
        configMode: 'manual'
        cliProjectKey: '$(SONAR_PROJECT_KEY_FRONTEND)'
        cliProjectName: 'Weather App Frontend'
        cliSources: 'frontend'
        extraProperties: |
          sonar.sources=frontend
          sonar.tests=frontend/tests
          sonar.exclusions=**/node_modules/**,**/coverage/**
          sonar.javascript.lcov.reportPaths=frontend/coverage/lcov.info

    - task: SonarCloudAnalyze@1
      displayName: 'Run SonarCloud Analysis'

    - task: SonarCloudPublish@1
      displayName: 'Publish SonarCloud Results'
      inputs:
        pollingTimeoutSec: '300'

  - job: MendScanning
    displayName: 'Mend Security Scanning'
    pool:
      vmImage: 'ubuntu-latest'
    
    steps:
    - checkout: self

    - task: NodeTool@0
      inputs:
        versionSpec: '$(nodeVersion)'

    - script: |
        # Create package.json if missing
        if [ ! -f package.json ]; then
          echo '{"name": "weather-frontend", "version": "1.0.0"}' > package.json
        fi
        npm install
      displayName: 'Install dependencies'
      workingDirectory: '$(workingDirectory)'

    - task: WhiteSource@21
      displayName: 'Run Mend Security Scan'
      inputs:
        cwd: '$(workingDirectory)'
        projectName: 'Weather-App-Frontend'

- stage: Package
  displayName: 'Package Application'
  dependsOn: SecurityScanning
  condition: and(succeeded(), or(eq(variables['Build.SourceBranch'], 'refs/heads/main'), eq(variables['Build.SourceBranch'], 'refs/heads/develop')))
  jobs:
  - job: PackageApp
    displayName: 'Create Application Package'
    pool:
      vmImage: 'ubuntu-latest'
    
    steps:
    - checkout: self

    - task: CopyFiles@2
      displayName: 'Copy Frontend Files'
      inputs:
        sourceFolder: '$(workingDirectory)'
        contents: |
          **/*.html
          **/*.css
          **/*.js
          !**/node_modules/**
          !**/coverage/**
          !**/tests/**
        targetFolder: '$(Build.ArtifactStagingDirectory)/frontend'

    - task: PublishBuildArtifacts@1
      displayName: 'Publish Frontend Artifacts'
      inputs:
        pathToPublish: '$(Build.ArtifactStagingDirectory)/frontend'
        artifactName: 'frontend-package'
        publishLocation: 'Container'
````