---
name: matlab-programming
description: Write, debug and speed up MATLAB code for engineering, science and data work, covering matrices and vectorization, indexing (logical, linear), element-wise vs. matrix operators, scripts vs. functions vs. live scripts, arguments validation blocks, tables and timetables for data, importing data (readtable, readmatrix), plotting and exporting figures, numerical methods (linear systems with backslash, ODEs with ode45, optimization, interpolation, curve fitting), signal processing basics, performance (preallocation, profiler), debugging with breakpoints, common errors (size mismatch, index out of bounds), and porting MATLAB to Python/NumPy or Octave. Use when someone writes MATLAB code, has a MATLAB error, needs to vectorize or speed up a script, plots data, solves ODEs or equations, or ports MATLAB code to Python.
---

# MATLAB Programming

## 1. Context

MATLAB release (e.g. R2025b, R2026b), toolboxes available (Signal Processing, Optimization, Statistics and Machine Learning, Simulink, etc.), whether GNU Octave compatibility matters, data sizes, and the exact error message with its line.

## 2. Core concepts

Everything is an array; indexing is **1-based**; `A(i,j)` is row, column; `A(:)` gives all elements as a column; `end` is the last index. Operators: `*` matrix multiply vs. `.*` element-wise (likewise `/` vs `./`, `^` vs `.^`); `'` is the complex conjugate transpose, `.'` the plain transpose. Logical indexing: `x(x > 0)`. Implicit expansion (R2016b+) broadcasts compatible sizes.

## 3. Functions and validation

```matlab
function [y, info] = smoothSignal(x, windowSize, method)
%SMOOTHSIGNAL Moving-window smoothing of a vector.
arguments
    x (:,1) double
    windowSize (1,1) {mustBeInteger, mustBePositive} = 5
    method (1,1) string {mustBeMember(method, ["mean","median"])} = "mean"
end
switch method
    case "mean"
        y = movmean(x, windowSize);
    case "median"
        y = movmedian(x, windowSize);
end
info = struct("window", windowSize, "method", method);
end
```
Put functions in their own files (or local functions at the end of scripts), use `arguments` blocks (R2019b+) for validation, and write help comments right below the signature.

## 4. Data with tables

```matlab
T = readtable("measurements.csv");
T.Time = datetime(T.Time, "InputFormat", "yyyy-MM-dd HH:mm:ss");
T = T(T.Temperature > -50 & T.Temperature < 150, :);   % filter rows
G = groupsummary(T, "Sensor", "mean", "Temperature");
TT = table2timetable(T, "RowTimes", "Time");
hourly = retime(TT(:, "Temperature"), "hourly", "mean");
writetable(G, "summary.csv");
```
(If `readtable` already parsed the column as datetime, skip the conversion; check with `class(T.Time)`.)

## 5. Plotting

```matlab
figure;
plot(hourly.Time, hourly.Temperature, "LineWidth", 1.5);
xlabel("Time"); ylabel("Temperature (°C)"); title("Hourly mean temperature");
grid on;
exportgraphics(gcf, "temperature.png", "Resolution", 300);
```
`tiledlayout`/`nexttile` for multiple plots, `hold on` to overlay, `legend`, and `exportgraphics` (for papers, vector output: `exportgraphics(gcf, "fig.pdf", "ContentType", "vector")`).

## 6. Numerical methods

- Linear systems: `x = A \ b` (never `inv(A)*b`: slower and less accurate); check `cond(A)`.
- ODEs: `[t, y] = ode45(@(t,y) [y(2); -9.81/L*sin(y(1))], [0 10], [pi/4; 0]);` (define `L` first); `ode15s` for stiff problems; tolerances via `odeset`.
- Roots/optimization: `fzero`, `fminsearch`, `fmincon` (Optimization Toolbox), `lsqcurvefit` (Optimization Toolbox).
- Interpolation and fitting: `interp1(x, y, xq, "spline")`, `polyfit`/`polyval`, `fit` (Curve Fitting Toolbox).
- Signals: `fft` (scale by length and build the frequency axis `f = (0:n-1)*(fs/n)`), `filter`, `designfilt`, `filtfilt` (zero-phase; both Signal Processing Toolbox).

## 7. Performance

Preallocate (`y = zeros(n,1)`) before loops; vectorize where it's clearer (loops are JIT-compiled and often fine now); don't grow arrays in loops; `profile on; ...; profile viewer` to find bottlenecks; `parfor` (Parallel Computing Toolbox) for independent iterations; avoid `eval`; use `single` or integer types for very large data where precision allows.

## 8. Debugging

Breakpoints (click a line number), `dbstop if error`, step through, inspect workspace variables, and check `size()` and `class()` of variables to test assumptions.

## 9. Common errors

- "Arrays have incompatible sizes for this operation": element-wise operands whose sizes can't broadcast (e.g. vectors of different lengths); check `size()`.
- "Incorrect dimensions for matrix multiplication": `*` with mismatched inner dimensions, often where `.*` was meant.
- "Index exceeds the number of array elements" / "Index in position 1 exceeds array bounds": off-by-one or wrong loop bounds.
- "Unrecognized function or variable": not on the path, a typo, or a variable shadowing a function (`which name -all`).
- "Undefined function for input arguments of type …": wrong type (e.g. cell instead of numeric: `cell2mat`, `str2double`).
- "Array indices must be positive integers or logical values": index of 0 or a non-integer.

## 10. Porting to Python / Octave

NumPy: 0-based indexing, `@` for matrix multiply and `*` element-wise, slices exclude the end (`a[0:3]` = MATLAB `a(1:3)`), row-major memory (MATLAB is column-major: use `order="F"` when reshaping to match), `scipy.integrate.solve_ivp` for ode45, `numpy.linalg.solve` for backslash, pandas for tables, matplotlib for plots. Octave runs much MATLAB code but lacks some newer features and most toolboxes (it doesn't enforce `arguments` blocks, and `"..."` creates char arrays rather than strings).

## Output

Working MATLAB functions or scripts with validation, vectorized alternatives with explanations, table-based data workflows, publication-ready plots, numerical method choices, profiler-guided speedups, error explanations with fixes, and Python/Octave translations.
