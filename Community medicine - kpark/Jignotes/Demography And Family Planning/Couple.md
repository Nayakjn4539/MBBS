---
status: Exam2
tags: []
subject: Community medicine - kpark
topic: Demography And Family Planning
up: 108.1
Date: 2026-07-31
Time: 10:42
video link:
---
# Couple Protection Rate (CPR)
The Couple Protection Rate (CPR) is an operational indicator of the prevalence of contraceptive practice within a community. It is defined as the percentage of eligible couples who are effectively protected against childbirth by one of the approved methods of family planning, namely sterilization, intrauterine devices (IUDs), condoms, or oral contraceptive pills. Sterilization currently accounts for over 60% of these effectively protected couples.

Demographers suggest that the demographic goal of a Net Reproduction Rate ($NRR = 1$) can only be achieved if the CPR exceeds 60%.

The formula for calculating CPR is:

$$ CPR = \frac{\text{Total number of eligible couples protected}}{\text{Total number of eligible couples in the community}} \times 100 $$

**Effective Couple Protection Rate (ECPR)** The Effective Couple Protection Rate goes a step further by taking into account the varying clinical effectivity of the approved family planning methods. The established effectivity rates used for this calculation are:

| Contraceptive Method | Effectivity | 
| --- | - | 
| Condoms | 50% | 
| IUDs | 95% | 
| Oral Contraceptive Pills (OCPs) | 100% | 
| Sterilization (Vasectomy or Tubectomy) | 100% |

# Target Couple
Historically, the term "target couple" was applied to couples who already had 2 to 3 living children, and family planning efforts were largely directed specifically toward this demographic.

Over time, the definition was gradually enlarged to include families with only one child or even newly married couples. This shift was intended to develop the acceptance of family planning ideas from the earliest possible stage. Because of this expansion, the term lost its original, narrow meaning, and the broader designation "eligible couple" is now the widely accepted standard used in community medicine.

# Eligible Couple
An "eligible couple" refers to a currently married couple wherein the wife is in her reproductive age group, which is generally assumed to be between 15 and 45 (or 49) years of age.

- **Demographics:** There are approximately 150 to 180 eligible couples per 1000 population in India.
- **Vulnerable Age Group:** About 20% of these eligible couples fall within the younger age bracket of 15 to 24 years.
- **Significance:** These couples are in active need of family planning services. To properly organize and track family planning efforts, an "Eligible Couple Register" is maintained as a basic, foundational document at the sub-center level by health workers.

# Small Family Norm
The "small family norm" is a central objective of the Family Welfare Programme in India. The underlying concept is that people should voluntarily adopt smaller family sizes to stabilize the country's population. Even small differences in family size have a massive impact on the national birth rate over a decade.

- **Symbol:** The program is famously symbolized by the inverted red triangle.
- **Evolution:** In the 1970s, the program initially advocated for a 3-child family model with the slogan _"Do Ya Teen Bas"_. By the 1980s, due to the seriousness of population growth, the campaign shifted strictly to a 2-child norm.
- **Current Themes:** Modern emphasis relies heavily on themes such as "Sons or Daughters - two will do", "Second child after 3 years" (to promote birth spacing), and ensuring universal immunization for children.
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
