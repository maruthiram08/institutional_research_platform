import * as React from 'react'

import { cn } from '@/lib/utils'

const alertVariants = {
  default: 'bg-white text-professional-950',
  destructive:
    'border-red-200 text-red-900 [&>svg]:text-red-900 dark:border-red-800 dark:text-red-50 dark:[&>svg]:text-red-50',
  success:
    'border-green-200 text-green-900 [&>svg]:text-green-900 dark:border-green-800 dark:text-green-50 dark:[&>svg]:text-green-50',
  warning:
    'border-yellow-200 text-yellow-900 [&>svg]:text-yellow-900 dark:border-yellow-800 dark:text-yellow-50 dark:[&>svg]:text-yellow-50',
  institutional:
    'border-blue-200 text-blue-900 [&>svg]:text-blue-900 dark:border-blue-800 dark:text-blue-50 dark:[&>svg]:text-blue-50',
}

const Alert = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement> & {
    variant?: keyof typeof alertVariants
  }
>(({ className, variant = 'default', ...props }, ref) => (
  <div
    ref={ref}
    role="alert"
    className={cn(
      'relative w-full rounded-lg border p-4 [&>svg~*]:pl-7 [&>svg+div]:translate-y-[-3px] [&>svg]:absolute [&>svg]:left-4 [&>svg]:top-4 [&>svg]:text-professional-950',
      alertVariants[variant],
      className
    )}
    {...props}
  />
))
Alert.displayName = 'Alert'

const AlertTitle = React.forwardRef<
  HTMLParagraphElement,
  React.HTMLAttributes<HTMLHeadingElement>
>(({ className, ...props }, ref) => (
  <h5
    ref={ref}
    className={cn('mb-1 font-medium leading-none tracking-tight', className)}
    {...props}
  />
))
AlertTitle.displayName = 'AlertTitle'

const AlertDescription = React.forwardRef<
  HTMLParagraphElement,
  React.HTMLAttributes<HTMLParagraphElement>
>(({ className, ...props }, ref) => (
  <div
    ref={ref}
    className={cn('text-sm [&_p]:leading-relaxed', className)}
    {...props}
  />
))
AlertDescription.displayName = 'AlertDescription'

export { Alert, AlertTitle, AlertDescription }