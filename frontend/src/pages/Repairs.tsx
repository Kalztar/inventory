import { useEffect, useState } from 'react';
import { useAuth } from '@/contexts/AuthContext';
import { DashboardLayout } from '@/components/layout/DashboardLayout';
import { DataTable, Column } from '@/components/ui/data-table';
import { Button } from '@/components/ui/button';
import { repairsApi, RepairRecord } from '@/lib/api';
import { Plus, Hammer } from 'lucide-react';
import { format } from 'date-fns';

export default function Repairs() {
  const { token } = useAuth();
  const [records, setRecords] = useState<RepairRecord[]>([]);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    async function fetchData() {
      if (!token) return;
      try {
        const response = await repairsApi.list(token, 0, 100);
        setRecords(response.items);
      } catch (error) {
        console.error('Failed to fetch repair records:', error);
      } finally {
        setIsLoading(false);
      }
    }
    fetchData();
  }, [token]);

  const columns: Column<RepairRecord>[] = [
    {
      header: 'Repair',
      cell: (item) => (
        <div className="flex items-center gap-3">
          <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-destructive/10 text-destructive">
            <Hammer className="h-5 w-5" />
          </div>
          <div>
            <p className="font-medium text-foreground">Item #{item.inventory_item_id}</p>
            <p className="text-sm text-muted-foreground">Reported by #{item.reported_by}</p>
          </div>
        </div>
      ),
    },
    {
      header: 'Description',
      cell: (item) => (
        <span className="max-w-xs truncate block">{item.description}</span>
      ),
    },
    {
      header: 'Reported At',
      cell: (item) => format(new Date(item.reported_at), 'MMM d, yyyy'),
    },
  ];

  return (
    <DashboardLayout>
      <div className="space-y-6">
        {/* Header */}
        <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
          <div>
            <h1 className="text-2xl font-bold text-foreground">Repairs</h1>
            <p className="text-muted-foreground mt-1">Track repair requests and progress</p>
          </div>
          <Button>
            <Plus className="mr-2 h-4 w-4" />
            Report Repair
          </Button>
        </div>

        {/* Table */}
        {isLoading ? (
          <div className="flex items-center justify-center h-64">
            <div className="animate-pulse text-muted-foreground">Loading repair records...</div>
          </div>
        ) : (
          <DataTable
            columns={columns}
            data={records}
            emptyMessage="No repair records found"
          />
        )}
      </div>
    </DashboardLayout>
  );
}
