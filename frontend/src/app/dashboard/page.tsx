'use client';

import Link from 'next/link';

export default function DashboardPage() {
  return (
    <div className="min-h-screen bg-gray-50 dark:bg-gray-900">
      <nav className="bg-white dark:bg-gray-800 shadow-sm">
        <div className="container mx-auto px-4 py-4">
          <h1 className="text-2xl font-bold text-gray-900 dark:text-white">
            ERP Dashboard
          </h1>
        </div>
      </nav>

      <div className="container mx-auto px-4 py-8">
        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          <StatCard title="Total Products" value="150" color="blue" />
          <StatCard title="Sales Orders" value="45" color="green" />
          <StatCard title="Purchase Orders" value="23" color="purple" />
          <StatCard title="Active Customers" value="89" color="yellow" />
        </div>

        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
          <QuickLink href="/inventory" title="Inventory" icon="📦" />
          <QuickLink href="/sales" title="Sales" icon="💰" />
          <QuickLink href="/purchases" title="Purchases" icon="🛒" />
          <QuickLink href="/customers" title="Customers" icon="👥" />
          <QuickLink href="/suppliers" title="Suppliers" icon="🏭" />
        </div>
      </div>
    </div>
  );
}

function StatCard({ title, value, color }: { title: string; value: string; color: string }) {
  const colorClasses: Record<string, string> = {
    blue: 'bg-blue-500',
    green: 'bg-green-500',
    purple: 'bg-purple-500',
    yellow: 'bg-yellow-500',
  };

  return (
    <div className="bg-white dark:bg-gray-800 p-6 rounded-lg shadow">
      <div className={`${colorClasses[color]} w-12 h-12 rounded-full flex items-center justify-center mb-4`}>
        <span className="text-white text-xl">📊</span>
      </div>
      <h3 className="text-gray-500 dark:text-gray-400 text-sm">{title}</h3>
      <p className="text-3xl font-bold text-gray-900 dark:text-white mt-2">{value}</p>
    </div>
  );
}

function QuickLink({ href, title, icon }: { href: string; title: string; icon: string }) {
  return (
    <Link href={href}>
      <div className="bg-white dark:bg-gray-800 p-6 rounded-lg shadow hover:shadow-lg transition-shadow cursor-pointer">
        <div className="text-3xl mb-2">{icon}</div>
        <h3 className="text-xl font-semibold text-gray-900 dark:text-white">{title}</h3>
      </div>
    </Link>
  );
}
