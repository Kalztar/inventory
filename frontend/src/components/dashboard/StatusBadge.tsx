import { cn } from '@/lib/utils';

interface StatusBadgeProps {
  status: string;
  className?: string;
}

const statusStyles: Record<string, string> = {
  available: 'status-available',
  in_use: 'status-assigned',
  assigned: 'status-assigned',
  maintenance: 'status-maintenance',
  pending: 'status-maintenance',
  repair: 'status-maintenance',
  disposed: 'status-disposed',
  completed: 'status-available',
  scheduled: 'status-assigned',
};

export function StatusBadge({ status, className }: StatusBadgeProps) {
  const normalizedStatus = status.toLowerCase().replace(/\s+/g, '_');
  const styleClass = statusStyles[normalizedStatus] || 'bg-muted text-muted-foreground';

  return (
    <span className={cn('status-badge', styleClass, className)}>
      {status.charAt(0).toUpperCase() + status.slice(1).replace(/_/g, ' ')}
    </span>
  );
}
