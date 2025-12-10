import { Box, Paper, Typography } from '@mui/material';
import {
  BarChart,
  Bar,
  PieChart,
  Pie,
  Cell,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from 'recharts';
import { useDataStore } from '../../store/dataStore';

export function StatsDashboard() {
  const { data } = useDataStore();

  if (!data) return null;

  // Calculate statistics
  const totalUniversities = data.universities.length;
  // Count only AI-tagged faculty
  const totalFaculty = Array.from(data.aiFacultyByUniversity.values())
    .reduce((sum, facultyList) => sum + facultyList.length, 0);
  const totalCourses = data.courses.length;
  const totalPrograms = data.programs.length;
  const totalResearchCenters = data.researchCenters.length;
  const aiRelatedCourses = data.courses.filter((c) => c.ai_related).length;
  const aiRelatedPercentage = Math.round((aiRelatedCourses / totalCourses) * 100);

  // Universities by region
  const regionCounts = data.universities.reduce((acc, univ) => {
    acc[univ.region] = (acc[univ.region] || 0) + 1;
    return acc;
  }, {} as Record<string, number>);

  const regionData = Object.entries(regionCounts).map(([region, count]) => ({
    region: region.replace(' (Region ', ' R').replace(')', ''),
    count,
  }));

  // Research centers by focus
  const focusCounts = data.researchCenters.reduce((acc, center) => {
    acc[center.focus] = (acc[center.focus] || 0) + 1;
    return acc;
  }, {} as Record<string, number>);

  const focusData = Object.entries(focusCounts)
    .map(([focus, count]) => ({ focus, count }))
    .sort((a, b) => b.count - a.count)
    .slice(0, 10);

  // AI tags distribution
  const aiTagsCounts = data.courses.reduce((acc, course) => {
    course.ai_tags?.forEach((tag) => {
      acc[tag] = (acc[tag] || 0) + 1;
    });
    return acc;
  }, {} as Record<string, number>);

  const aiTagsData = Object.entries(aiTagsCounts)
    .map(([tag, count]) => ({ tag, count }))
    .sort((a, b) => b.count - a.count)
    .slice(0, 8);

  return (
    <Box>
      <Typography variant="h4" sx={{ mb: 4 }}>
        Statistics Overview
      </Typography>

      {/* Summary Cards */}
      <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 3, mb: 4 }}>
        <Paper sx={{ p: 2, textAlign: 'center', backgroundColor: '#e8f5e9', flex: '1 1 150px', minWidth: '150px' }}>
          <Typography variant="h4" color="primary">
            {totalUniversities}
          </Typography>
          <Typography variant="body2" color="text.secondary">
            Universities
          </Typography>
        </Paper>
        <Paper sx={{ p: 2, textAlign: 'center', backgroundColor: '#e3f2fd', flex: '1 1 150px', minWidth: '150px' }}>
          <Typography variant="h4" color="primary">
            {totalFaculty}
          </Typography>
          <Typography variant="body2" color="text.secondary">
            Faculty
          </Typography>
        </Paper>
        <Paper sx={{ p: 2, textAlign: 'center', backgroundColor: '#fff3e0', flex: '1 1 150px', minWidth: '150px' }}>
          <Typography variant="h4" color="primary">
            {totalCourses}
          </Typography>
          <Typography variant="body2" color="text.secondary">
            Courses
          </Typography>
        </Paper>
        <Paper sx={{ p: 2, textAlign: 'center', backgroundColor: '#f3e5f5', flex: '1 1 150px', minWidth: '150px' }}>
          <Typography variant="h4" color="primary">
            {totalPrograms}
          </Typography>
          <Typography variant="body2" color="text.secondary">
            Programs
          </Typography>
        </Paper>
        <Paper sx={{ p: 2, textAlign: 'center', backgroundColor: '#e0f2f1', flex: '1 1 150px', minWidth: '150px' }}>
          <Typography variant="h4" color="primary">
            {totalResearchCenters}
          </Typography>
          <Typography variant="body2" color="text.secondary">
            Research Centers
          </Typography>
        </Paper>
        <Paper sx={{ p: 2, textAlign: 'center', backgroundColor: '#fce4ec', flex: '1 1 150px', minWidth: '150px' }}>
          <Typography variant="h4" color="primary">
            {aiRelatedPercentage}%
          </Typography>
          <Typography variant="body2" color="text.secondary">
            AI-Related Courses
          </Typography>
        </Paper>
      </Box>

      {/* Charts */}
      <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 3 }}>
        <Paper sx={{ p: 3, flex: '1 1 400px' }}>
          <Typography variant="h6" sx={{ mb: 2 }}>
            Universities by Region
          </Typography>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={regionData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="region" angle={-45} textAnchor="end" height={100} />
              <YAxis />
              <Tooltip />
              <Bar dataKey="count" fill="#2c5f2d" />
            </BarChart>
          </ResponsiveContainer>
        </Paper>
        <Paper sx={{ p: 3, flex: '1 1 400px' }}>
          <Typography variant="h6" sx={{ mb: 2 }}>
            Research Centers by Focus (Top 10)
          </Typography>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={focusData} layout="vertical">
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis type="number" />
                <YAxis dataKey="focus" type="category" width={120} />
                <Tooltip />
                <Bar dataKey="count" fill="#4a7c59" />
              </BarChart>
            </ResponsiveContainer>
          </Paper>
        <Paper sx={{ p: 3, flex: '1 1 400px' }}>
          <Typography variant="h6" sx={{ mb: 2 }}>
            AI-Related Courses Distribution
          </Typography>
            <ResponsiveContainer width="100%" height={300}>
              <PieChart>
                <Pie
                  data={[
                    { name: 'AI-Related', value: aiRelatedCourses },
                    { name: 'Other', value: totalCourses - aiRelatedCourses },
                  ]}
                  cx="50%"
                  cy="50%"
                  labelLine={false}
                  label={({ name, percent }) => `${name} ${percent ? (percent * 100).toFixed(0) : 0}%`}
                  outerRadius={80}
                  fill="#8884d8"
                  dataKey="value"
                >
                  <Cell fill="#2c5f2d" />
                  <Cell fill="#e0e0e0" />
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
          </Paper>
        <Paper sx={{ p: 3, flex: '1 1 400px' }}>
          <Typography variant="h6" sx={{ mb: 2 }}>
            Top AI/ML Course Tags
          </Typography>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={aiTagsData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="tag" angle={-45} textAnchor="end" height={100} />
                <YAxis />
                <Tooltip />
                <Bar dataKey="count" fill="#6b9a7a" />
              </BarChart>
            </ResponsiveContainer>
          </Paper>
      </Box>
    </Box>
  );
}

