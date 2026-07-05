import { Route, Routes } from 'react-router-dom'
import Landing from './pages/Landing.jsx'
import Login from './pages/Login.jsx'
import Register from './pages/Register.jsx'
import Dashboard from './pages/Dashboard.jsx'
import HealthProfile from './pages/HealthProfile.jsx'
import Foods from './pages/Foods.jsx'
import Recommendations from './pages/Recommendations.jsx'
import MealPlan from './pages/MealPlan.jsx'
import Chat from './pages/Chat.jsx'
import Layout from './components/Layout.jsx'
import ProtectedRoute from './components/ProtectedRoute.jsx'

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<Landing />} />
      <Route path="/login" element={<Login />} />
      <Route path="/register" element={<Register />} />
      <Route element={<ProtectedRoute><Layout /></ProtectedRoute>}>
        <Route path="/dashboard" element={<Dashboard />} />
        <Route path="/health-profile" element={<HealthProfile />} />
        <Route path="/foods" element={<Foods />} />
        <Route path="/recommendations" element={<Recommendations />} />
        <Route path="/meal-plan" element={<MealPlan />} />
        <Route path="/chat" element={<Chat />} />
      </Route>
    </Routes>
  )
}
