'use client';

import Navbar from '@/components/Navbar';
import EmployeeList from '@/features/employees/EmployeeList';

export default function EmployeesPage() {
  return (
    <>
      <Navbar />
      <div className="min-h-screen bg-gray-50 dark:bg-gray-900 py-8">
        <div className="container mx-auto px-4">
          <div className="mb-6">
            <h1 className="text-3xl font-bold text-gray-900 dark:text-white">
              Employee Management
            </h1>
            <p className="text-gray-600 dark:text-gray-400 mt-2">
              Manage your organization's employees
            </p>
          </div>
          <EmployeeList />
        </div>
      </div>
    </>
  );
}
