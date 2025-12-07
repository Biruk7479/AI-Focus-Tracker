# AI Study Focus Tracker

## Overview
The **AI Study Focus Tracker** is an AI-powered tool designed to monitor student focus during study or online learning sessions. By leveraging computer vision technologies, it aims to improve productivity by detecting distractions and providing real-time feedback.

## Problem Statement
Distractions during remote study sessions hinder student performance. Current productivity tools often rely on unreliable self-reporting. This project aims to solve this by using objective computer vision metrics.

## Proposed Solution
The Focus Tracker employs machine learning and computer vision (OpenCV/MediaPipe) to detect distractions—such as yawning, phone use, or looking away—offering real-time feedback and weekly focus reports.

## Core Features
- **Face and Gesture Detection**: Monitors user engagement.
- **Distraction Alerts**: Real-time notifications (e.g., pop-up or sound) when focus is lost.
- **Logged Analytics**: Tracks focus levels over time.
- **Privacy First**: All processing is done locally on the device.

## Tech Stack
- **Language**: Python
- **Libraries**: OpenCV, MediaPipe, NumPy
- **Tools**: Git, GitHub

## Getting Started

### Prerequisites
- Python 3.8+
- Webcam

### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/your-org/ai-focus-tracker.git
   cd ai-focus-tracker
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Usage
Run the main application:
```bash
python src/main.py
```

## Roadmap
- [ ] **Month 1**: Research, setup, and core detection modules.
- [ ] **Month 2**: Integration, alert system, and optimization.
- [ ] **Month 3**: Logging, reporting interface, and user testing.

## Contributing
We welcome contributions from the AI and Robotics Club members! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details on our code of conduct and the process for submitting pull requests.

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments
- AI and Robotics Club Technical Team
- Open-source projects: OpenFace, GazeTracking, etc.
