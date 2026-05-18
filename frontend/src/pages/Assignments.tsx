import { useEffect, useState } from 'react';
import { useAuth } from '@/contexts/AuthContext';
import { DashboardLayout } from '@/components/layout/DashboardLayout';
import { DataTable, Column } from '@/components/ui/data-table';
import { Button } from '@/components/ui/button';
import { assignmentsApi, Assignment } from '@/lib/api';
import { Plus, ClipboardList } from 'lucide-react';
import { format } from 'date-fns';

export default function Assignments() {
  const { token } = useAuth();
  const [assignments, setAssignments] = useState<Assignment[]>([]);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    async function fetchData() {
      if (!token) return;
      try {
        const response = await assignmentsApi.list(token, 0, 100);
        setAssignments(response.items);
      } catch (error) {
        console.error('Failed to fetch assignments:', error);
      } finally {
        setIsLoading(false);
      }
    }
    fetchData();
  }, [token]);

  const columns: Column<Assignment>[] = [
    {
      header: 'Assignment',
      cell: (item) => (
        <div className="flex items-center gap-3">
          <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-primary/10 text-primary">
            <ClipboardList className="h-5 w-5" />
          </div>
          <div>
            <p className="font-medium text-foreground">Item #{item.inventory_item_id}</p>
            <p className="text-sm text-muted-foreground">User #{item.user_id}</p>
          </div>
        </div>
      ),
    },
    {
      header: 'Assigned Date',
      cell: (item) => format(new Date(item.assigned_date), 'MMM d, yyyy'),
    },
    {
      header: 'Returned Date',
      cell: (item) =>
        item.returned_date ? format(new Date(item.returned_date), 'MMM d, yyyy') : '-',
    },
    {
      header: 'Notes',
      cell: (item) => (
        <span className="max-w-xs truncate block">{item.notes || '-'}</span>
      ),
    },
  ];

  return (
    <DashboardLayout>
      <div className="space-y-6">
        {/* Header */}
        <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
          <div>
            <h1 className="text-2xl font-bold text-foreground">Assignments</h1>
            <p className="text-muted-foreground mt-1">Track item assignments to users</p>
          </div>
          <Button>
            <Plus className="mr-2 h-4 w-4" />
            New Assignment
          </Button>
        </div>

        {/* Table */}
        {isLoading ? (
          <div className="flex items-center justify-center h-64">
            <div className="animate-pulse text-muted-foreground">Loading assignments...</div>
          </div>
        ) : (
          <DataTable
            columns={columns}
            data={assignments}
            emptyMessage="No assignments found"
          />
        )}
      </div>
    </DashboardLayout>
  );
}
