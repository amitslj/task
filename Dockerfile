# Base Image
FROM artifactorycloud.ual.com/eha-base-images/python:latest

# Set Working Directory
WORKDIR /app

# Install MKDOCS and required Plugins
RUN pip3 install \
    --root-user-action=ignore \
    --no-cache-dir \
    --upgrade pip \
    --upgrade setuptools \
    mkdocs \
    mkdocs-glightbox \
    pymdown-extensions \
    pygments \
    mkdocs-redirects \
    mkdocs-git-authors-plugin \
    mkdocs-git-revision-date-localized-plugin \
    mkdocs-material \
    mkdocs-video \
    mkdocs-awesome-pages-plugin \
    mkdocs-minify-plugin

# Copy the Mkdocs project to the contiainer
COPY . .

# Expose default ports
EXPOSE 8000

# Start the Mkdcos Server
CMD ["mkdocs", "serve", "--dev-addr=0.0.0.0:8000"]
