# Home Assistant Agent Toolkit 🏠🤖

A specialized toolkit for **Agentic AI** (like Antigravity or Gemini) to manage, troubleshoot, and document a Home Assistant smart home.

This toolkit treats the AI as a **Power User**, giving it direct access to API diagnostics and local configuration registries.

## 🚀 Key Features

- **Advanced Diagnostics**: Access full Logbook and Entity History to troubleshoot "flapping" sensors or network storms.
- **Context-Aware Inventory**: An auto-generator that parses Home Assistant's local registry files (`.storage`) to build a Markdown map of your home (Device name + Area + Entity ID).
- **Lightweight & Direct**: Python-based API client with zero middleware, running directly within your AI Agent's environment.

## 📂 Contents

- `ha_client.py`: The API "nerve center" for states and service calls.
- `generate_inventory.py`: Script to build a physical device map for AI context.
- `.env.example`: Configuration template for your HA session.

## 🛠️ Setup

1.  **Clone this toolkit** into your AI Agent's project directory.
2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Configure Environment**:
    Copy `.env.example` to `.env` and provide your:
    - `HA_URL`: Local or public address of your instance.
    - `HA_TOKEN`: A Long-Lived Access Token from your HA Profile.
    - `HA_CONFIG_PATH`: (Optional) Path to your HA `.storage` directory if you want to use the Inventory Generator.

## 🧠 Brain Rules Integration

To get the most out of this toolkit, add the following to your AI Agent's "Brain Rules" or System Prompt:

### Home Assistant Expert Protocol
- **Inventory First**: Always consult `inventory.md` before implementing automations to ensure correct entity/area mapping.
- **Deep Audit**: Use `ha_client.py --history` when troubleshooting unexpected device behavior.

## 📜 Usage Examples

**Test Connection:**
```bash
python ha_client.py --test
```

**Find Why a Sensor Triggered:**
```bash
python ha_client.py --logbook "2026-01-28T08:00:00Z"
```

**Regenerate Device Map:**
```bash
python generate_inventory.py > inventory.md
```

