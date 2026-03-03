# Custom Plugins

Custom plugins extend the functionality of Harness IDP by integrating additional tools, services, and capabilities into your developer portal.

## Overview

Custom plugins allow you to:
- Integrate third-party services and APIs
- Create custom UI components
- Extend catalog capabilities
- Add custom actions and workflows
- Integrate with internal tools and systems

## Plugin Types

### Frontend Plugins
Frontend plugins extend the UI with new pages, components, and visualizations.

**Common Use Cases:**
- Custom dashboards
- Integration with monitoring tools
- Service health widgets
- Cost analysis views

### Backend Plugins
Backend plugins add new API endpoints and backend functionality.

**Common Use Cases:**
- Custom catalog providers
- Integration with internal APIs
- Custom authentication providers
- Data aggregation services

## Development Environment Setup

### Prerequisites
- macOS with admin rights (for Apple Silicon setup)
- Internet access
- Basic command line familiarity

### One-Click Setup Script

**Copy and paste this complete command into your Terminal:**

!!! tip "How to run this"
    1. Open Terminal (press `Cmd + Space`, type "Terminal", press Enter)
    2. Copy the entire code block below
    3. Paste into Terminal and press Enter
    4. The script will run automatically

```bash
cat > ~/Desktop/setup_idp.sh << 'SCRIPT_END'
#!/usr/bin/env bash
set -euo pipefail

echo "========================================="
echo "IDP Plugin Development Environment Setup"
echo "========================================="
echo ""

echo "[1/8] Installing Xcode Command Line Tools (if needed)"
if ! xcode-select -p >/dev/null 2>&1; then
  xcode-select --install || true
  echo "⚠️  Please complete the CLT GUI install and re-run this script if prompted."
  exit 1
fi

echo "[2/8] Installing Homebrew (if needed)"
if ! command -v brew >/dev/null 2>&1; then
  /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
fi

echo "[3/8] Initializing Homebrew in PATH"
if ! grep -q 'brew shellenv' "$HOME/.bash_profile" 2>/dev/null; then
  echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> "$HOME/.bash_profile"
fi
eval "$(/opt/homebrew/bin/brew shellenv)" 2>/dev/null || true

echo "[4/8] Installing nvm"
brew install nvm || true
mkdir -p "$HOME/.nvm"
if ! grep -q 'NVM_DIR' "$HOME/.bash_profile" 2>/dev/null; then
  echo 'export NVM_DIR="$HOME/.nvm"' >> "$HOME/.bash_profile"
fi
if ! grep -q 'opt/nvm/nvm.sh' "$HOME/.bash_profile" 2>/dev/null; then
  echo '[ -s "/opt/homebrew/opt/nvm/nvm.sh" ] && . "/opt/homebrew/opt/nvm/nvm.sh"' >> "$HOME/.bash_profile"
fi
if ! grep -q 'nvm use --silent default' "$HOME/.bash_profile" 2>/dev/null; then
  echo 'nvm use --silent default' >> "$HOME/.bash_profile"
fi
export NVM_DIR="$HOME/.nvm"
[ -s "/opt/homebrew/opt/nvm/nvm.sh" ] && . "/opt/homebrew/opt/nvm/nvm.sh"

echo "[5/8] Installing Node 20.19.6 and npm 10.8.2 via nvm"
nvm install 20.19.6 || true
nvm alias default 20.19.6
nvm use 20.19.6
npm i -g npm@10.8.2

echo "[6/8] Enabling Corepack (Yarn)"
npm i -g corepack || true
corepack enable || true

echo "[7/8] Python venv on Desktop (env)"
cd "$HOME/Desktop"
python3 -m venv ./env || true
. ./env/bin/activate
python -m pip install --upgrade pip setuptools
deactivate

echo "[8/8] Cloning Harness Backstage Plugins and installing deps"
mkdir -p "$HOME/Desktop/IDPplugin"
cd "$HOME/Desktop/IDPplugin"
if [ ! -d "$HOME/Desktop/IDPplugin/.git" ] && [ ! -f "$HOME/Desktop/IDPplugin/README.md" ]; then
  if [ ! -d "$HOME/Desktop/IDPplugin/backstage-plugins" ] && [ ! -f "$HOME/Desktop/IDPplugin/package.json" ]; then
    git clone https://github.com/harness/backstage-plugins .
  fi
fi

corepack enable || true
yarn -v || true
yarn install

echo ""
echo "========================================="
echo "✅ Setup Complete!"
echo "========================================="
echo "Node: $(node -v) | npm: $(npm -v) | Yarn: $(yarn -v)"
echo "Repo: $HOME/Desktop/IDPplugin"
echo "Python venv: $HOME/Desktop/env"
echo ""
echo "To activate Python venv: source ~/Desktop/env/bin/activate"
echo "To use Node: source ~/.bash_profile && nvm use 20.19.6"
SCRIPT_END

chmod +x ~/Desktop/setup_idp.sh && echo "✅ Script created at ~/Desktop/setup_idp.sh" && echo "" && echo "🚀 Running setup..." && ~/Desktop/setup_idp.sh
```

!!! warning "Important"
    - Run the script from Terminal (not by double-clicking in Finder)
    - If you see errors, read them carefully and follow any instructions
    - The script will take several minutes to complete

### After Setup is Complete

```bash
node -v   # v20.19.6
npm -v    # 10.8.2
yarn -v   # 4.x
ls -la ~/Desktop/IDPplugin
source ~/Desktop/env/bin/activate && pip --version && deactivate
```

Navigate to the plugin directory to start developing:

```bash
cd ~/Desktop/IDPplugin
```

---

Once you've developed your plugin, build and package it:

```bash
cd ~/Desktop/IDPplugin

# Clean the Yarn cache
yarn cache clean

# Build the plugin
yarn build

# Package the plugin (creates .tgz file)
yarn pack
```

The `yarn pack` command will generate a `.tgz` file in your plugin directory (e.g., `harness-backstage-plugin-your-plugin-1.0.0.tgz`).

### Upload to Harness IDP

1. **Navigate to Harness IDP Custom Plugins page:**
   
   Go to: [https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/idp-admin/plugins/custom](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/idp-admin/plugins/custom)

2. **Click "Add New Plugin"**

3. **Upload the .tgz file:**
   - Click the upload button
   - Select the `.tgz` file generated by `yarn pack`

4. **Provide the package name:**
   - Enter your plugin's package name (e.g., `@harnessio/backstage-plugin-your-plugin`)
   - This should match the `name` field in your plugin's `package.json`

5. **Submit and wait:**
   - Click "Save" or "Submit"
   - ⏱️ **Wait 30-40 minutes** for the plugin to be processed and appear in the Harness console

!!! info "Deployment Timeline"
    After uploading, it typically takes **30-40 minutes** for your custom plugin to be processed and become available in the Harness IDP console.

### Verify Plugin Deployment

After the waiting period:

1. Go to your Harness IDP instance
2. Navigate to the Plugins section
3. Your custom plugin should now appear in the available plugins list
4. You can now add it to your IDP instance and configure it

---

### Manual Setup Steps

#### 1. Xcode Command Line Tools

Install CLT for compilers and headers:

```bash
xcode-select --install
```

Verify installation:

```bash
xcode-select -p
# Expected: /Library/Developer/CommandLineTools
```

#### 2. Homebrew

Install Homebrew (Apple Silicon path: `/opt/homebrew`):

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

Add to PATH for bash:

```bash
echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.bash_profile
eval "$(/opt/homebrew/bin/brew shellenv)"
```

Verify:

```bash
brew --version
```

#### 3. Node.js via nvm (Recommended)

Install and set Node 20.19.6 via nvm:

```bash
brew install nvm
mkdir -p ~/.nvm
echo 'export NVM_DIR="$HOME/.nvm"' >> ~/.bash_profile
echo '[ -s "/opt/homebrew/opt/nvm/nvm.sh" ] && . "/opt/homebrew/opt/nvm/nvm.sh"' >> ~/.bash_profile
echo 'nvm use --silent default' >> ~/.bash_profile
source ~/.bash_profile

nvm install 20.19.6
nvm alias default 20.19.6
nvm use 20.19.6
```

Verify versions:

```bash
node -v   # v20.19.6
npm -v    # 10.8.2
```

#### 4. Yarn via Corepack

Enable Corepack and verify Yarn:

```bash
npm i -g corepack
corepack enable
yarn -v   # 4.12.0
```

#### 5. Python Virtual Environment (Optional)

Create a virtual environment for Python tooling:

```bash
cd ~/Desktop
python3 -m venv ./env
source ./env/bin/activate
python -m pip install --upgrade pip setuptools
pip --version
```

**Notes:**
- Use `source ./env/bin/activate` in each new shell before working
- Deactivate with `deactivate`

#### 6. Clone Harness Backstage Plugins Repository

```bash
mkdir -p ~/Desktop/IDPplugin
cd ~/Desktop/IDPplugin
git clone https://github.com/harness/backstage-plugins
cd backstage-plugins

# Ensure Node/Yarn
source ~/.bash_profile
nvm use 20.19.6
corepack enable
yarn -v

# Install dependencies
yarn install

# Build and test (optional)
yarn build
yarn test
```

### Creating a New Plugin

Use the Backstage CLI to scaffold a new plugin:

```bash
cd ~/Desktop/IDPplugin/backstage-plugins
source ~/.bash_profile
nvm use 20.19.6
corepack enable
yarn new --select plugin
```

Follow the interactive prompts to name and place your plugin within the monorepo.

## Basic Plugin Structure

```typescript
import { createPlugin } from '@backstage/core-plugin-api';

export const customPlugin = createPlugin({
  id: 'custom-plugin',
  routes: {
    root: rootRouteRef,
  },
});
```

### Plugin Configuration

Add your plugin configuration to `app-config.yaml`:

```yaml
customPlugin:
  baseUrl: https://api.example.com
  apiKey: ${CUSTOM_PLUGIN_API_KEY}
```

## Installing Custom Plugins

### 1. Add Plugin Dependency

```bash
yarn add @internal/plugin-custom
```

### 2. Import and Register

In your `packages/app/src/App.tsx`:

```typescript
import { CustomPluginPage } from '@internal/plugin-custom';

// Add to routes
<Route path="/custom-plugin" element={<CustomPluginPage />} />
```

### 3. Add Navigation Item

Update `packages/app/src/components/Root/Root.tsx`:

```typescript
import ExtensionIcon from '@material-ui/icons/Extension';

<SidebarItem icon={ExtensionIcon} to="custom-plugin" text="Custom Plugin" />
```

---

## Building and Deploying Your Plugin

### Build the Plugin

Once you've developed your plugin, build and package it:

```bash
cd ~/Desktop/IDPplugin

# Clean the Yarn cache
yarn cache clean

# Build the plugin
yarn build

# Package the plugin (creates .tgz file)
yarn pack
```

The `yarn pack` command will generate a `.tgz` file in your plugin directory (e.g., `harness-backstage-plugin-your-plugin-1.0.0.tgz`).

### Upload to Harness IDP

1. **Navigate to Harness IDP Custom Plugins page:**
   
   Go to: [https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/idp-admin/plugins/custom](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/module/idp-admin/plugins/custom)

2. **Click "Add New Plugin"**

3. **Upload the .tgz file:**
   - Click the upload button
   - Select the `.tgz` file generated by `yarn pack`

4. **Provide the package name:**
   - Enter your plugin's package name (e.g., `@harnessio/backstage-plugin-your-plugin`)
   - This should match the `name` field in your plugin's `package.json`

5. **Submit and wait:**
   - Click "Save" or "Submit"
   - ⏱️ **Wait 30-40 minutes** for the plugin to be processed and appear in the Harness console

!!! info "Deployment Timeline"
    After uploading, it typically takes **30-40 minutes** for your custom plugin to be processed and become available in the Harness IDP console.

### Verify Plugin Deployment

After the waiting period:

1. Go to your Harness IDP instance
2. Navigate to the Plugins section
3. Your custom plugin should now appear in the available plugins list
4. You can now add it to your IDP instance and configure it

---

## Plugin Development Best Practices

### Security
- Always validate and sanitize input data
- Use environment variables for sensitive credentials
- Implement proper authentication and authorization
- Follow OWASP security guidelines

### Performance
- Implement caching where appropriate
- Use pagination for large data sets
- Optimize API calls and reduce payload sizes
- Implement proper error handling and retry logic

### Documentation
- Provide clear setup instructions
- Document all configuration options
- Include usage examples
- Maintain a changelog

### Testing
- Write unit tests for business logic
- Implement integration tests
- Test error scenarios
- Validate with real data

## Common Plugin Examples

### 1. Cost Monitoring Plugin
Integrate with cloud cost management tools to display cost metrics for services.

### 2. Security Scanning Plugin
Display security scan results and vulnerabilities for catalog entities.

### 3. Deployment Status Plugin
Show real-time deployment status across environments.

### 4. Documentation Plugin
Integrate with internal documentation systems.

### 5. Metrics Dashboard Plugin
Display custom metrics and KPIs for services.

## Plugin Registry

Available internal plugins:

| Plugin Name | Description | Status |
|------------|-------------|--------|
| AWS Cost | Display AWS cost metrics | Active |
| Dynatrace | Application monitoring integration | Active |
| Veracode | Security scanning results | Active |
| Kong | API Gateway management | Active |
| Terraform | Infrastructure as Code status | Beta |

## Troubleshooting

### Development Environment Issues

#### Homebrew not found
If `brew` is not found, ensure PATH init lines exist in `~/.bash_profile` and reload:

```bash
source ~/.bash_profile
```

#### Compiler failures
Re-run CLT install or reset:

```bash
sudo xcode-select --reset
xcode-select -p
```

#### Node version conflicts
If `node` points to Homebrew instead of nvm, unlink Homebrew Node and re-source profile:

```bash
brew unlink node || true
brew unlink node@20 || true
source ~/.bash_profile
which node && node -v
```

#### PATH Initialization Order
Ensure `~/.bash_profile` initializes Homebrew, then nvm, and selects the default Node:

```bash
printf '%s\n' \
        'eval "$(/opt/homebrew/bin/brew shellenv)"' \
        'export NVM_DIR="$HOME/.nvm"' \
        '[ -s "/opt/homebrew/opt/nvm/nvm.sh" ] && . "/opt/homebrew/opt/nvm/nvm.sh"' \
        'nvm use --silent default' >> ~/.bash_profile
source ~/.bash_profile
```

### Plugin Not Loading
1. Verify plugin is properly installed in `package.json`
2. Check for TypeScript compilation errors
3. Ensure plugin is properly exported and imported
4. Review browser console for errors

### Configuration Issues
1. Validate `app-config.yaml` syntax
2. Ensure environment variables are set
3. Check plugin documentation for required config

### Performance Issues
1. Review API call frequency
2. Implement caching strategies
3. Check network requests in browser dev tools
4. Profile component rendering

## Useful Commands

### Homebrew Maintenance

Update and health check:
```bash
brew update
brew doctor
```

Upgrade packages:
```bash
brew upgrade
```

List installed packages:
```bash
brew list --formula
brew list --cask
```

### Node Version Management

Switch Node versions:
```bash
nvm use 20.19.6
nvm list
```

Set default Node version:
```bash
nvm alias default 20.19.6
```

## Resources

- [Backstage Plugin Development](https://backstage.io/docs/plugins/)
- [TypeScript Documentation](https://www.typescriptlang.org/docs/)
- [React Best Practices](https://react.dev/learn)

## Support

For plugin development support:
- Join our Slack channel: `#harness-idp-plugins`
- Submit issues to the platform team
- Attend office hours for guidance
- Review existing plugin examples in our repository

## Contributing

Interested in contributing a plugin?

1. Review our plugin development guidelines
2. Submit a proposal to the platform team
3. Follow code review process
4. Document your plugin thoroughly
5. Provide examples and tests

---

**Last Updated:** December 2025  
**Maintained by:** Harness IDP Platform Team
