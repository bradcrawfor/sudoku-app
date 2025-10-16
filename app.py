#!/usr/bin/env python3
import aws_cdk as cdk
from aws_cdk import (
    Stack,
    aws_s3 as s3,
    aws_cloudfront as cloudfront,
    aws_cloudfront_origins as origins,
    aws_s3_deployment as s3deploy,
    RemovalPolicy
)

class SudokuStack(Stack):
    def __init__(self, scope, construct_id, **kwargs):
        super().__init__(scope, construct_id, **kwargs)

        # S3 bucket for hosting
        bucket = s3.Bucket(
            self, "SudokuBucket",
            public_read_access=False,
            block_public_access=s3.BlockPublicAccess.BLOCK_ALL,
            removal_policy=RemovalPolicy.DESTROY,
            auto_delete_objects=True
        )

        # CloudFront distribution with S3 origin
        distribution = cloudfront.Distribution(
            self, "SudokuDistribution",
            default_behavior=cloudfront.BehaviorOptions(
                origin=origins.S3Origin(bucket),
                viewer_protocol_policy=cloudfront.ViewerProtocolPolicy.REDIRECT_TO_HTTPS
            ),
            default_root_object="sudoku.html"
        )

        # Deploy files to S3
        s3deploy.BucketDeployment(
            self, "SudokuDeployment",
            sources=[s3deploy.Source.asset(".", exclude=["venv/**", "cdk.out/**", "*.pyc", "__pycache__/**"])],
            destination_bucket=bucket,
            distribution=distribution,
            distribution_paths=["/*"],
            prune=False
        )

        # Output CloudFront URL
        cdk.CfnOutput(self, "CloudFrontURL", 
                     value=f"https://{distribution.distribution_domain_name}",
                     description="Sudoku Application URL")

app = cdk.App()
SudokuStack(app, "SudokuStack")
app.synth()
