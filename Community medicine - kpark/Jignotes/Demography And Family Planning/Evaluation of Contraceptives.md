---
status: pending
tags: []
subject: Community medicine - kpark
topic: Demography and Family Planning
up: 103.2
Date: 2026-07-31
Time: 11:21
video link:
---
The evaluation of contraceptive methods generally focuses on assessing their efficacy by measuring the number of unplanned or accidental pregnancies that occur during a specified period of exposure and use. In biostatistics and epidemiology, the two primary analytical methods used to evaluate contraceptive effectiveness are the Pearl Index and Life-Table Analysis.

# Contraceptive Efficacy Assessment

## 1. Pearl Index (PI)

The Pearl Index, or Pearl rate, is the most commonly used statistical technique in clinical trials for measuring the effectiveness of a birth control method. It is strictly defined as the number of contraceptive failures (accidental pregnancies) per $100$ woman-years (HWY) of exposure.

The primary formula to calculate the Pearl Index is:

$$ \text{Pearl Index} = \frac{\text{Total accidental pregnancies}}{\text{Total months of exposure}} \times 1200 $$

In this formula, the numerator must include every known conception, regardless of its ultimate outcome (e.g., live birth, stillbirth, or abortion). The factor $1200$ represents the total number of months in $100$ years. For accurate exposure calculations in the denominator, periods of non-exposure must be deducted, specifically $10$ months for a full-term pregnancy and $4$ months for an abortion. A minimum of $600$ months of exposure is statistically necessary before drawing firm conclusions in a use-effectiveness trial.

An alternative calculation based on menstrual cycles is also utilized:

$$ \text{Pearl Index} = \frac{\text{Total accidental pregnancies}}{\text{Total no. of menstrual cycles experienced}} \times 1300 $$

The multiplier $1300$ is applied under the assumption that the average menstrual cycle length is $28$ days, yielding approximately $13$ cycles per year.

**Limitations of the Pearl Index:**

- It assumes a constant failure rate over time, which is fundamentally flawed because method failure rates typically decline with the duration of use.
- It provides an accurate statistical estimation of per-year risk only if the overall pregnancy rate is very low.
- It provides no information on factors other than accidental pregnancy, such as patient dissatisfaction, medical side effects, or lost-to-follow-up rates.

## 2. Life-Table Analysis (LTA)

Life-Table Analysis mathematically overcomes the limitations of the Pearl Index by calculating a failure rate for each specific month of contraceptive use. By computing cumulative failure rates, LTA allows for the valid comparison of different methods across specific lengths of exposure. Women who exit a study for reasons other than an unintended pregnancy are statistically censored, contributing their exposure only up to the time of their exit. Due to these adjustments, Life-Table Analysis is considered a far superior and more robust statistical measure than the Pearl Index.

# Failure Rates of Contraceptive Methods

The following table summarizes the average failure rates (Pearl Index) for various contraceptive methods during the first year of use:

|Contraceptive Method|Pearl Index (Failures per 100 HWY)|
|---|---|
|No method|80|
|Rhythm (Calendar) Method|24|
|Coitus interruptus|18|
|Vaginal sponge (Parous women)|20 - 40|
|Vaginal sponge (Nulliparous women)|9 - 20|
|Diaphragm|12|
|Male condoms|2 - 14|
|Female condoms|5 - 21|
|Centchroman (Saheli)|1.83 - 2.84|
|Intrauterine Devices (IUD)|0.5 - 2.0|
|Female sterilization|0.4|
|Male sterilization|0.15|
|Oral pill|0.1 - 0.5|

# Evaluation of Family Planning in Health Services

When evaluating family planning not just as individual contraceptive efficacy but as a community health program, a World Health Organization (WHO) Expert Committee established five tiers of evaluation:

1. **Evaluation of need:** Assessing the demographic, socio-economic, and health needs for family planning in a given population (e.g., using current maternal mortality rates to indicate the need for family planning).
2. **Evaluation of plans:** Appraising the feasibility and overall adequacy of the proposed program plans before and during deployment.
3. **Evaluation of performance:** Quantifying the operational aspects of the program, including clinic and mobile services, contraceptive distribution, the response rate (number and characteristics of new acceptors), and cost analysis.
4. **Evaluation of effects:** Measuring longitudinal changes in community knowledge, attitudes, motivation, and behaviors regarding family planning.
5. **Evaluation of impact:** Analyzing the ultimate long-term demographic and health outcomes. Indices for impact evaluation include changes in family size, birth intervals, age of the mother at first and last birth, birth order, abortion frequencies, and measurable declines in the crude birth rate and population growth rate.
---
```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
