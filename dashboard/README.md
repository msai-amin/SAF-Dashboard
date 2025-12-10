# SAF AI Dashboard

Interactive web dashboard for visualizing university forestry programs, faculty, courses, and research centers.

## Features

- **Interactive Map View**: Geographic visualization of all universities
- **Network Graph**: Relationship visualization between entities
- **Statistics Dashboard**: Overview charts and metrics
- **Search & Filter**: Full-text search and advanced filtering
- **Detail Views**: Comprehensive information for each entity

## Getting Started

### Installation

```bash
npm install
```

### Development

```bash
npm run dev
```

### Build

```bash
npm run build
```

### Preview Production Build

```bash
npm run preview
```

## Data Updates

The dashboard uses validated data files from `public/DB/validated/`:

- `universities.csv` - University data with geolocation (51 universities)
- `departments.json` - Department information (558 departments)
- `programs.csv` - Program data (338 program entries)
- `courses.json` - Course catalog (1,190 courses)
- `faculty.json` - Faculty data (143 faculty members)
- `research_centers.json` - Research centers (74 centers)
- `relationships.json` - Entity relationships (2,142 valid relationships)

To update the data, replace the files in `public/DB/validated/` and refresh the page. All files in this folder have been validated for ID consistency and referential integrity.

## Tech Stack

- React 18+ with TypeScript
- Vite for build tooling
- Material-UI (MUI) for components
- Leaflet for maps
- vis-network for network graphs
- Recharts for charts
- Zustand for state management
- React Router for navigation

## Project Structure

```
dashboard/
├── public/
│   └── DB/
│       └── validated/   # Validated data files (primary data source)
├── src/
│   ├── components/      # React components
│   ├── hooks/          # Custom React hooks
│   ├── services/       # Data loading and processing
│   ├── store/          # State management
│   ├── types/          # TypeScript types
│   └── utils/          # Utility functions
└── package.json
```
