---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 209
---

# Hepatitis E

### Etiology and Transmission
*   **Pathogen**: Caused by the Hepatitis E virus (HEV), which is responsible for outbreaks of [[Acute viral Hepatitis|viral hepatitis]]. 
*   **Transmission**: The primary mechanism of spread is through the **faeco-oral route**. 

*(Please independently verify the following supplementary information as it expands beyond the provided text: HEV is a positive-sense, single-stranded RNA virus belonging to the Hepeviridae family. Transmission frequently occurs via ingestion of contaminated drinking water in developing countries, or occasionally through consumption of undercooked meat in developed nations.)*

### Clinical Features
*   **General Presentation**: Usually presents as an acute, self-limiting liver infection. 
*   **Risk in Pregnancy**: This is the most critical clinical aspect of the disease. HEV infection causes **severe infection in pregnancy**, carrying a significantly high mortality rate of **15–20%**. 

*(Please independently verify the following supplementary information: Standard symptoms include a prodrome of [[fever]], malaise, and nausea, followed by [[jaundice]], [[Chronic Liver Disease|hepatomegaly]], and dark urine. In pregnant women, especially during the third trimester, the infection can rapidly progress to fulminant hepatic failure, disseminated intravascular coagulation, and catastrophic fetal loss.)*

> [!warning] Diagram Alert
> flowchart depicting the faeco-oral transmission cycle of Hepatitis E virus and its pathogenesis leading to severe complications in pregnancy

### Diagnosis
*(Please independently verify the following supplementary information: Diagnosis is primarily established through serology by detecting anti-HEV IgM antibodies in the blood, or by identifying HEV RNA via [[Recombinant DNA technology and polymerase chain reaction|polymerase chain reaction]] (PCR) in blood or stool samples.)*

### Management and Prevention
*   **Prevention**: The absolute cornerstone of controlling Hepatitis E is the implementation of strict **hygiene measures**. 

*(Please independently verify the following supplementary information: There is no specific [[Influenza#Antiviral Therapy|antiviral therapy]] for acute Hepatitis E. Management relies on [[Missed Miscarriage#Supportive Care|supportive care]], including adequate hydration, rest, and nutritional support. Pregnant women or those displaying signs of [[acute liver failure]] require urgent hospitalization and intensive monitoring.)*

### Summary Table

| Feature | Characteristics |
| :--- | :--- |
| **Causative Agent** | Hepatitis E virus |
| **Transmission** | Primarily the faeco-oral route |
| **Highest Risk Group** | Pregnant women (High risk of severe infection) |
| **Mortality in Pregnancy** | 15–20% |
| **Prophylaxis** | Strict hygiene measures |

### Easy to Remember Mnemonic
**The 4 E's of Hepatitis E**
*   **E**nteric transmission (faeco-oral route)
*   **E**pidemics (Often waterborne)
*   **E**xpectant mothers are at high risk (15-20% mortality)
*   **E**radicated by excellent hygiene measures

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
