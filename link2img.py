"""Link2Img · Streamlit entry point."""
from io import BytesIO

import streamlit as st
from suite import render


def connect():
    import boto3
    bucket = st.secrets["S3_BUCKET"]
    client = boto3.client(
        "s3", region_name="eu-west-3",
        aws_access_key_id=st.secrets["AWS_ACCESS_KEY_ID"],
        aws_secret_access_key=st.secrets["AWS_SECRET_ACCESS_KEY"],
    )

    def upload(data, key, mime):
        client.upload_fileobj(BytesIO(data), bucket, key, ExtraArgs={"ContentType": mime})
        return f"https://static.ora.ma/{key}"
    return upload


render("Link2Img", connect)
