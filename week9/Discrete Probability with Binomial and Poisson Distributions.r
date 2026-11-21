library(ggplot2)

# Compare lambda = 2, 4, and 10 on one plot
x_vals <- 0:25
multi_pois <- data.frame(
  events = rep(x_vals, 3),
  probability = c(
    dpois(x_vals, lambda = 2),
    dpois(x_vals, lambda = 4),
    dpois(x_vals, lambda = 10)
  ),
  lambda = factor(rep(c("λ = 2", "λ = 4", "λ = 10"), each = length(x_vals)),
                  levels = c("λ = 2", "λ = 4", "λ = 10"))
)

ggplot(multi_pois, aes(x = events, y = probability, fill = lambda)) +
  geom_bar(stat = "identity", position = "identity", alpha = 0.6) +
  labs(
    title = "Comparing Poisson Distributions Across Rates (λ)",
    x = "Number of Extreme Storms",
    y = "Probability",
    fill = "Rate"
 
 ) +
  theme_minimal()