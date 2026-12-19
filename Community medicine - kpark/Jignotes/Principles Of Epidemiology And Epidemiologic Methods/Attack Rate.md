---
status: pending
tags: []
subject: Community medicine - kpark
topic: Principles Of Epidemiology And Epidemiologic Methods
up: 20.1
Date: 2026-03-31
Time: 20:40
video link:
---
# Attack Rate (AR)

An **Attack Rate** is a specialized form of incidence rate used when the population is exposed to a risk for a strictly limited period of time, such as during an epidemic or outbreak (e.g., food poisoning). It directly reflects the extent and speed of the epidemic spread.

**Formula:** $$ \text{Attack Rate} = \frac{\text{Number of new cases of a specified disease during a specified time interval}}{\text{Total population at risk during the same interval}} \times 100 $$

**Clinical Relevance:** It helps public health authorities evaluate the immediate impact of a short-term exposure (like a contaminated well or a specific social gathering) and dictates the scale of the emergency response.

---

# Secondary Attack Rate (SAR)

**Secondary Attack Rate** (SAR) is an indicator used to measure the communicability (infectiousness) of a disease within a closed, defined population (such as a family, household, or hostel). It counts the number of exposed individuals who develop the disease within the range of one **Incubation Period** following exposure to the primary case.

**Formula:** $$ \text{SAR} = \frac{\text{Exposed persons developing disease within the range of IP}}{\text{Total number of exposed susceptible contacts}} \times 100 $$

**Crucial Rules for SAR Calculation:**

1. **Exclude the Primary Case:** The primary case is always excluded from _both_ the numerator and the denominator.
2. **Count only "Susceptibles":** The denominator must ONLY include individuals who are strictly susceptible. Individuals who are already immunized (vaccinated) or possess natural immunity from a prior infection are excluded.

**Table: SAR of Common Infectious Diseases**

| Disease                              | Secondary Attack Rate (SAR) |
| :----------------------------------- | :-------------------------- |
| **[[Chickenpox]]**<br>**[[Pertussis]]** | $\sim 90\%$ |                      
|**[[Mumps]]**|$\sim 86\%$|
|**[[Measles]]**|$> 80\%$|
|**[[Smallpox]]**|$30 - 45\%$|

> **Mnemonic to remember High SAR Diseases ($>80\%$):** _“**C**razy **P**ests **M**ake **M**adness”_ **C**hickenpox, **P**ertussis, **M**easles, **M**umps. _(Smallpox has a "small" SAR of $30 - 45\%$)._

---

# Basic Reproduction Number ($R_0$)

The **Basic Reproduction Number** ($R_0$) represents the average number of new (secondary) cases arising from a single infected case in a population that is _completely susceptible_ (i.e., possessing no immunity and in the absence of any preventive interventions).

**Determinants of $R_0$:**

1. _Duration of infectiveness_ of the disease.
2. _Transmission probability_ per contact between a susceptible and infected individual.
3. _Average rate of contact_ between susceptible and infected individuals.

**Interpretation of $R_0$:**

- **$R_0 = 1$:** Infection levels are maintained steadily. The disease is **Endemic**.
- **$R_0 > 1$:** The number of cases will amplify. An **Epidemic** occurs.
- **$R_0 < 1$:** The number of cases will decline. The disease will eventually die out.

---

# Effective Reproduction Number ($R_e$ or $R$)

The **Effective Reproduction Number** evaluates the transmission potential of a disease in a _real-world population_ where some individuals are already immune (due to previous exposure, vaccination, or control measures).
<font color="#ff0000">Effective reproduction Number is  Better than Basic reproduction Number</font>

**Formula:** $$ R_e = R_0 \times S $$ _(Where $S$ is the proportion of susceptible individuals in the population)_

**Clinical Relevance:** While $R_0$ is a theoretical maximum, $R_e$ tells us what is happening _right now_. If a mass vaccination campaign successfully reduces the susceptible pool ($S$), it pulls the $R_e$ below $1$, effectively halting the epidemic (achieving **[[Tetanus (General and Neonatal)|Herd Immunity]]**). For example, during the 1919 Influenza pandemic, $R_0$ was $2.8$, but if half the population was immune ($S = 0.5$), the effective reproduction number ($R_e$) would drop to $1.4$.

>[!Warning] Diagram alert: 
>Flowchart demonstrating a primary case transmitting to secondary cases over time (Serial Interval), illustrating Basic Reproduction Number and Secondary Attack Rate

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
