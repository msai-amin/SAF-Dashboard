# SAF AI Dashboard

A comprehensive interactive dashboard for exploring forestry and natural resources programs, faculty, courses, and research centers across universities in the United States and Canada. This dashboard provides insights into AI/ML applications in forestry education and research.

## 🌲 Overview

The SAF AI Dashboard is designed to help students, researchers, and educators discover and explore:
- **51 Universities** offering forestry and natural resources programs
- **558+ Departments** across these institutions
- **338+ Academic Programs** (undergraduate and graduate)
- **1,190+ Courses** with AI/ML-related course identification
- **311+ Faculty Members** with AI/ML expertise
- **74+ Research Centers** focused on forestry and natural resources

The dashboard features interactive maps, network visualizations, search capabilities, and detailed statistics to help users understand the landscape of forestry education and research.

## ✨ Features

### 🗺️ Interactive Map View
- Geographic visualization of all universities
- Click on markers to view detailed university information
- Filter by region, state, control type, SAF accreditation, and land-grant status
- Real-time statistics display

### 📊 Statistics Dashboard
- Overview of key metrics (universities, faculty, courses, programs, research centers)
- Visualizations including:
  - Universities by region
  - Research centers by focus area
  - AI-related course distribution
  - Top AI/ML course tags

### 🔍 Advanced Search
- **Keyword Search**: Search across universities, departments, programs, courses, faculty, and research centers
- **Semantic Search**: AI-powered search that understands meaning and context (falls back to keyword search if model unavailable)
- Filter by entity type
- Real-time search results with relevance scoring

### 🕸️ Network Graph Visualization
- Interactive relationship network showing connections between:
  - Universities and departments
  - Departments and programs
  - Programs and courses
  - Faculty and departments
  - Research centers and universities
- Multiple layout options (hierarchical, circular, force-directed)
- Filter by relationship type and entity
- Node selection for detailed information

### 📚 Detailed University Profiles
- Comprehensive information for each university including:
  - Location and basic information
  - Departments and programs
  - Courses (with AI/ML tagging)
  - Faculty members with expertise areas
  - Research centers and their focus areas
  - SAF accreditation status
  - Land-grant status

## 🚀 Getting Started

### Prerequisites

- **Node.js** (v18 or higher recommended)
- **npm** or **yarn**
- Modern web browser (Chrome, Firefox, Safari, Edge)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/msai-amin/SAF-Dashboard.git
   cd SAF-AI-Dashboard
   ```

2. **Navigate to the dashboard directory**
   ```bash
   cd dashboard
   ```

3. **Install dependencies**
   ```bash
   npm install
   ```

4. **Start the development server**
   ```bash
   npm run dev
   ```

5. **Open your browser**
   - The application will be available at `http://localhost:5173` (or the port shown in the terminal)

### Building for Production

```bash
npm run build
```

The production build will be created in the `dashboard/dist` directory.

## 📁 Project Structure

```
SAF-AI-Dashboard/
├── dashboard/                 # Frontend React application
│   ├── public/
│   │   └── DB/               # Data files (JSON, CSV, Markdown)
│   │       └── validated/    # Validated and cleaned data
│   ├── src/
│   │   ├── components/       # React components
│   │   │   ├── DetailViews/  # University detail views
│   │   │   ├── Layout/       # Layout components
│   │   │   ├── Map/          # Map visualization components
│   │   │   ├── NetworkGraph/ # Network graph components
│   │   │   ├── Search/       # Search components
│   │   │   └── Statistics/   # Statistics components
│   │   ├── hooks/            # Custom React hooks
│   │   ├── pages/            # Page components
│   │   ├── services/         # Data and API services
│   │   ├── store/            # State management (Zustand)
│   │   ├── types/            # TypeScript type definitions
│   │   └── utils/            # Utility functions
│   └── package.json
├── DB/                        # Source data files
│   ├── validated/            # Validated data files
│   └── university-profiles/  # University profile markdown files
└── README.md                  # This file
```

## 📊 Data Sources

The dashboard uses validated data from multiple sources:

- **Universities**: 51 institutions with geolocation data
- **Departments**: 558+ departments across all universities
- **Programs**: 338+ academic programs (SAF-accredited and non-accredited)
- **Courses**: 1,190+ courses with AI/ML tagging
- **Faculty**: 311+ faculty members with AI/ML expertise
- **Research Centers**: 74+ research centers and institutes

All data is stored in JSON and CSV formats in the `dashboard/public/DB/validated/` directory.

### Data Validation

- ✅ ID consistency checks
- ✅ Referential integrity validation
- ✅ Data cleaning and standardization
- ✅ Schema validation against data model

## 🛠️ Technologies Used

### Frontend
- **React 19** - UI framework
- **TypeScript** - Type safety
- **Material-UI (MUI)** - Component library
- **React Router** - Routing
- **Zustand** - State management
- **Leaflet** - Map visualization
- **vis-network** - Network graph visualization
- **Recharts** - Chart library
- **Vite** - Build tool

### Data Processing
- **PapaParse** - CSV parsing
- **@xenova/transformers** - Semantic search (optional)

## 🎯 Key Features Explained

### AI/ML Course Identification
Courses are tagged with AI/ML relevance based on keywords and content analysis. Tags include:
- Machine Learning
- Deep Learning
- Remote Sensing
- GIS
- Data Science
- Computer Vision
- Natural Language Processing
- And more...

### Semantic Search
The dashboard includes semantic search capabilities using transformer models. If the model is unavailable, it automatically falls back to keyword search.

### Network Visualization
The network graph shows relationships between entities, helping users understand:
- Which departments offer which programs
- Which faculty are associated with which departments
- How research centers connect to universities
- Course-to-program mappings

## 📝 Usage Guide

### Navigating the Dashboard

1. **Map View** (`/`): Start here to see all universities on an interactive map
2. **Overview** (`/overview`): View statistics and key metrics
3. **Search** (`/search`): Search for specific universities, faculty, courses, etc.
4. **Network** (`/network`): Explore relationships between entities
5. **Statistics** (`/statistics`): View detailed statistics and visualizations

### Using Search

1. Navigate to the Search page
2. Enter your search query
3. Choose between Keyword or Semantic search mode
4. Optionally filter by entity type
5. Click on results to view detailed information

### Using the Network Graph

1. Navigate to the Network page
2. Select entity types to display
3. Choose a layout (hierarchical, circular, or force-directed)
4. Click on nodes to view details
5. Use filters to focus on specific relationship types

## 🔧 Development

### Running in Development Mode

```bash
cd dashboard
npm run dev
```

### Building for Production

```bash
cd dashboard
npm run build
```

### Linting

```bash
cd dashboard
npm run lint
```

## 📈 Data Updates

The dashboard data can be updated by:

1. Modifying files in `DB/validated/`
2. Running sync scripts (if available) to update dashboard data
3. Validating data consistency
4. Rebuilding the dashboard

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Data Contribution Guidelines

When contributing data:
- Ensure all IDs are consistent across files
- Validate data against the schema
- Include proper citations for external data
- Update relevant relationship files

## 📄 License

This project is part of the SAF (Society of American Foresters) initiative. Please refer to the repository for specific licensing information.

## 🙏 Acknowledgments

- Society of American Foresters (SAF)
- All contributing universities and faculty members
- Open source libraries and tools used in this project

## 📧 Contact

For questions, issues, or contributions, please open an issue on the GitHub repository.

## 🔗 Links

- **Repository**: [GitHub](https://github.com/msai-amin/SAF-Dashboard)
- **Society of American Foresters**: [SAF Website](https://www.eforester.org/)

---

**Note**: This dashboard is actively maintained and updated. Data accuracy is validated regularly, but users should verify critical information directly with institutions.

