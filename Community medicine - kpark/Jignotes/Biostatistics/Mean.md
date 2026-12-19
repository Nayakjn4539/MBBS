---
status: pending
tags: []
subject:
topic:
up: 192
Date: 2026-04-23
Time: 09:51
video link:
---
# Mean
In biostatistics, an average or measure of central tendency is a summary index describing the central point or the most characteristic value of a set of measurements. The most widely used measure of central tendency is the **Mean**.
#### What is the Mean?
- The mean (often referred to simply as the arithmetic mean) is the expected value of a variable.
- It acts as a single central value around which all other observations in a dataset are dispersed, giving a mental picture of the data's central position.
#### How Does it Function?
- **Calculation:** The mean functions by mathematically incorporating every single observation in a dataset. It is calculated by summing up all the observed values of a variable and then dividing that total by the number of observations.
- **Sensitivity to Extremes:** Because it uses every data point, the mean is highly sensitive to extreme or abnormal values (outliers). For instance, a single exceptionally high or low value can pull the mean away from the true center, sometimes making it an unrepresentative or distorted measure for highly skewed data.

#### What is it Used For?

- **Describing Data:** It is primarily used to describe the "typical" value or center of a normally distributed (bell-shaped) continuous variable.
- **Foundation for Dispersion:** The mean serves as the baseline for calculating measures of variation or dispersion, such as mean deviation, variance, and standard deviation.
- **Tests of Significance:** Because it utilizes all observations in the data, the mean is crucial for drawing statistical inferences and applying parametric tests of significance, such as the Z-test and Student's t-test, to compare different sample groups.

#### Types of Mean

There are several variations of the mean used depending on the data structure and distribution:

**1. Arithmetic Mean** This is the standard average.

- **For Ungrouped Data:** $$\bar{X} = \frac{\sum x_i}{N}$$ Where $x_i$ represents each individual observation and $N$ is the total number of observations. Alternatively, it can be calculated using an assumed mean (working origin) $w$: $\bar{X} = w + \frac{\sum (x_i - w)}{N}$.
- **For Grouped (Continuous) Data:** When data is organized into frequency distribution tables, three methods can be used:
    - _Direct Method:_ $$\bar{X} = \frac{\sum fm}{N}$$ (Where $f$ is the class frequency, $m$ is the midpoint of the class, and $N = \sum f$).
    - _Short-cut Method:_ $$\bar{X} = A + \frac{\sum fd}{N}$$ (Where $A$ is the arbitrary/assumed mean, and $d = m - A$).
    - _Step-deviation Method:_ $$\bar{X} = A + \left( \frac{\sum fd'}{N} \right) \times h$$ (Where $h$ is the class interval size, and $d' = d/h$).

**2. Weighted Mean (Grand Mean or Mean of Means)**

- **Function and Use:** This type of mean is used when combining the averages of different groups that have varying sizes, frequencies, or "weights." Instead of simply averaging the group means, it calculates the total value contributed by each group so that larger groups influence the mean more heavily.
- **Formula:** $$\bar{X}_w = \frac{\sum fX}{n}$$ For combining two distinct groups, it is calculated as: $$\bar{X}_w = \frac{\bar{X}_1 f_1 + \bar{X}_2 f_2}{f_1 + f_2}$$ (Where $\bar{X}_1$ and $\bar{X}_2$ are the means of the two groups, and $f_1$ and $f_2$ are their respective frequencies).

**3. Geometric Mean**

- **Function and Use:** The geometric mean is used for data with an exponential trend or highly skewed distributions. Because it uses logarithmic transformation, it is far less influenced by extreme outlying values compared to the arithmetic mean, making it a better option for describing typical values in rightward-skewed data (such as C-reactive protein levels).
- **Formula:** It is calculated by taking the arithmetic mean of log-transformed data and converting it back by exponentiation: $$\text{Geometric Mean} = \exp\left[ \frac{\sum \ln(x_i)}{N} \right]$$
**4. Harmonic Mean**
- **Function and Use:** This type of mean is specifically utilized for inverse, rate, or fractional data. Along with the geometric mean, the harmonic mean is highly useful when dealing with extreme values or datasets that cover a huge range.
- **How it Functions:** The harmonic mean is essentially the reciprocal of the arithmetic mean of the reciprocals of the data values. It functions by heavily weighting smaller values and discounting extreme high values, which is why it is strictly used for positive real numbers.
- **Formula for Ungrouped Data:** $$HM = \frac{N}{\sum \left(\frac{1}{x_i}\right)}$$ _(Where $N$ is the total number of observations and $x_i$ represents each individual observation in the dataset)._
- **Formula for Grouped Data:** When data is organized into a frequency distribution, the formula incorporates the frequency ($f$) of each class: $$HM = \frac{N}{\sum \left(\frac{f_i}{x_i}\right)}$$ _(Where $N$ is the total number of observations $\sum f_i$, $f_i$ is the frequency of the class, and $x_i$ is the midpoint of the class interval)._

#### Advantages of the Mean

- **Comprehensive:** The mean is considered the best and most robust measure of central tendency for continuous data because it utilizes every single observation in the dataset.
- **Simplicity:** It is mathematically straightforward, making it very easy to calculate and understand.
- **Foundation for Further Analysis:** The arithmetic mean is the most commonly used statistical parameter. It serves as the baseline for calculating measures of variation (like mean deviation and standard deviation) and is essential for conducting further inferential statistics and parametric tests of significance.

#### Disadvantages and Limitations of the Mean

- **Highly Sensitive to Outliers:** The most significant drawback of the arithmetic mean is that it is unduly affected by abnormal, extreme, or stray values (outliers). Because it incorporates every number, a single exceptionally high or low observation can heavily pull the mean, resulting in a distorted and unrepresentative central value.
- **Unsuitable for Skewed Data:** When data is asymmetrical (skewed) or contains extreme outliers, the mean loses its validity as a central point. In these scenarios, the median is a much better, closer-to-truth indicator of the central value.
- **Impractical Values:** Sometimes, calculating the mean can result in mathematically correct but practically ridiculous values (for example, calculating that the average number of children born to a woman in a specific location is 4.76, which is biologically impossible).

#### The Mean in Different Data Distributions

The position of the mean relative to the median and mode changes depending on the shape of the data distribution:

- **Normal (Gaussian) Distribution:** In a perfectly symmetrical, bell-shaped curve, the data is evenly distributed. Here, the **Mean = Median = Mode**, and all three coincide at the exact center of the curve.
- **Right (Positive) Skewed Distribution:** When a distribution has extreme high values, the long tail extends to the right. This pulls the mean higher than the other measures, resulting in: **Mean > Median > Mode**.
- **Left (Negative) Skewed Distribution:** When a distribution has extreme low values, the long tail extends to the left. This pulls the mean lower than the other measures, resulting in: **Mean < Median < Mode**.
---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
