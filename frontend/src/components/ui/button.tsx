import * as React from "react"

const buttonVariants = {
  default: "bg-blue-600 text-white hover:bg-blue-700 disabled:opacity-50",
  destructive: "bg-red-600 text-white hover:bg-red-700 disabled:opacity-50",
  outline: "border border-gray-300 hover:bg-gray-100 disabled:opacity-50",
  secondary: "bg-gray-200 text-gray-900 hover:bg-gray-300 disabled:opacity-50",
  ghost: "hover:bg-gray-100 disabled:opacity-50",
}

export interface ButtonProps
  extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: keyof typeof buttonVariants
  size?: "sm" | "md" | "lg" | "icon"
}

const Button = React.forwardRef<HTMLButtonElement, ButtonProps>(
  ({ className, variant = "default", size = "md", ...props }, ref) => {
    const baseStyles = "inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium transition-colors focus-visible:outline-none ring-offset-background disabled:cursor-not-allowed"
    
    const sizeStyles = {
      sm: "h-9 px-3 text-xs",
      md: "h-10 px-4 py-2",
      lg: "h-12 px-8",
      icon: "h-10 w-10",
    }

    return (
      <button
        className={`${baseStyles} ${buttonVariants[variant]} ${sizeStyles[size]} ${className || ""}`}
        ref={ref}
        {...props}
      />
    )
  }
)
Button.displayName = "Button"

export { Button }
