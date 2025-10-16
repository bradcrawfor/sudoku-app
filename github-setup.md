# GitHub Actions Setup for Sudoku App

## 1. Create GitHub Repository
```bash
git init
git add .
git commit -m "Initial Sudoku app with CDK infrastructure"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/sudoku-app.git
git push -u origin main
```

## 2. Add AWS Credentials to GitHub Secrets
Go to your GitHub repository → Settings → Secrets and variables → Actions

Add these secrets:
- `AWS_ACCESS_KEY_ID`: Your AWS access key
- `AWS_SECRET_ACCESS_KEY`: Your AWS secret key

## 3. Automatic Deployment
- Push to `main` branch triggers deployment
- Pull requests trigger validation (no deployment)
- Check Actions tab for deployment status
- CloudFront URL displayed in workflow logs

## 4. Get AWS Credentials
```bash
# If using AWS CLI
aws configure list
aws sts get-caller-identity

# Or create new IAM user with programmatic access
# Attach policy: AdministratorAccess (for CDK deployment)
```
