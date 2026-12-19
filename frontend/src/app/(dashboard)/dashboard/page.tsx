'use client';

import { useEffect, useState } from 'react';
import { reportsAPI } from '@/services/api';
import Card from '@/components/ui/Card';

interface DashboardStats {
  products: { total: number; low_stock: number };
  sales: { total_orders: number; pending_orders: number; this_month_revenue: number };
  purchases: { total_orders: number; pending_orders: number };
  employees: { total: number };
}

export default function DashboardPage() {
  const [stats, setStats] = useState<DashboardStats | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchStats();
  }, []);

  const fetchStats = async () => {
    try {
      const response = await reportsAPI.getDashboardStats();
      setStats(response.data);
    } catch (error) {
      console.error('Failed to fetch stats:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <div className="text-center py-12">Loading dashboard...</div>;
  }

  return (
    <div>
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 dark:text-white">
          Dashboard
        </h1>
        <p className="text-gray-600 dark:text-gray-400 mt-2">
          Welcome to your ERP dashboard
        </p>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
        <StatCard
          title="Total Products"
          value={stats?.products.total || 0}
          subtitle={`${stats?.products.low_stock || 0} low stock`}
          color="blue"
        />
        <StatCard
          title="Sales Orders"
          value={stats?.sales.total_orders || 0}
          subtitle={`${stats?.sales.pending_orders || 0} pending`}
          color="green"
        />
        <StatCard
          title="Purchase Orders"
          value={stats?.purchases.total_orders || 0}
          subtitle={`${stats?.purchases.pending_orders || 0} pending`}
          color="purple"
        />
        <StatCard
          title="Employees"
          value={stats?.employees.total || 0}
          subtitle="Active employees"
          color="yellow"
        />
      </div>

      {/* Charts and Tables */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <Card title="Recent Activity">
          <p className="text-gray-500">No recent activity</p>
        </Card>
        
        <Card title="Quick Stats">
          <div className="space-y-4">
            <div>
              <p className="text-sm text-gray-600 dark:text-gray-400">This Month Revenue</p>
              <p className="text-2xl font-bold text-gray-900 dark:text-white">
                ${stats?.sales.this_month_revenue.toFixed(2) || '0.00'}
              </p>
            </div>
          </div>
        </Card>
      </div>
    </div>
  );
}

function StatCard({ title, value, subtitle, color }: { title: string; value: number; subtitle: string; color: string }) {
  const colorClasses: Record<string, string> = {
    blue: 'bg-blue-500',
    green: 'bg-green-500',
    purple: 'bg-purple-500',
    yellow: 'bg-yellow-500',
  };

  return (
    <div className="bg-white dark:bg-gray-800 rounded-lg shadow p-6">
      <div className={`${colorClasses[color]} w-12 h-12 rounded-full flex items-center justify-center mb-4`}>
        <span className="text-white text-xl">📊</span>
      </div>
      <h3 className="text-gray-500 dark:text-gray-400 text-sm font-medium">{title}</h3>
      <p className="text-3xl font-bold text-gray-900 dark:text-white mt-2">{value}</p>
      <p className="text-sm text-gray-500 dark:text-gray-400 mt-1">{subtitle}</p>
    </div>
  );
}
