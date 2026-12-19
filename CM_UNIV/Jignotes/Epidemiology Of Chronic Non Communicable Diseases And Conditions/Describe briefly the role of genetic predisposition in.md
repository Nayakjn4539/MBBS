---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Chronic Non Communicable Diseases And Conditions
up: 220
---

# Describe briefly the role of genetic predisposition in

### Role of Genetic Predisposition in Cancer

The etiology of cancer is inherently multifactorial, representing a complex interrelationship between a host's hereditary susceptibility and environmental carcinogenic stimuli. While environmental factors (like tobacco and diet) drive a vast majority of malignancies, genetic factors lay the foundational susceptibility for tumorigenesis.

#### 1. Key Epidemiological Features of Inherited Susceptibility
Certain distinct clinical and epidemiological patterns should immediately arouse the suspicion of an inherited genetic predisposition to cancer. These include:
*   **Early onset of the disease** (presenting at a much younger age than the general population).
*   **Familial clustering**, where parents and/or multiple siblings are similarly affected.
*   **Unusual sex distribution**, such as the disease occurring in the less commonly affected sex.
*   **High incidence in specific ethnic groups** or isolated populations.

*Statistically, a sibling of a cancer patient generally has **twice the risk** of developing cancer at the exact same site compared to the general population.*

#### 2. Specific Genotypic and Phenotypic Associations
A genetic predisposition may be involved in as many as **10-25% of cases** of relatively common malignancies, such as cancer of the breast or colon. 

**A. Single Gene / Mendelian Disorders (Autosomal Dominant)**
*   <u>**Familial Polyposis Coli:**</u> Genetically determined as an autosomal dominant trait, this condition carries a very high and definitive risk of developing colonic malignancy.
*   <u>**Retinoblastoma:**</u> Exhibits a strong hereditary component and has a high tendency to occur in siblings and children of the same affected parent. 
*   <u>**Neurofibromatosis:**</u> Another autosomal dominant trait known to predispose individuals to specific tumors.

**B. Chromosomal Abnormalities**
*   <u>**Down's Syndrome (Trisomy 21):**</u> Children with Down's syndrome (Mongols) have a significantly higher genetically-driven risk of developing **Leukemia** compared to normal children.

**C. Blood Group Associations**
*   <u>**Blood Group 'A':**</u> Individuals possessing blood group A have a **20% higher risk** of developing **Gastric (Stomach) cancer** compared to those with blood groups B and O.

**D. Common Cancers with Genetic Links**
*   <u>**Breast and Colon Cancer:**</u> Both have a major genetic component (e.g., familial non-polyposis colon cancer), though distinguishing purely familial cases from non-familial cases can sometimes be difficult due to shared family environments and dietary habits.

> [!warning] Diagram Alert
> A pedigree chart depicting an autosomal dominant pattern of inheritance for a familial cancer syndrome (e.g., Familial Polyposis Coli), highlighting affected individuals across three generations.

---

#### 💡 Mnemonic to Remember Genetic Predispositions
To remember the classic examples of genetic predispositions in cancer, just remember that a **C-R-A-B** walks sideways into your genes!

*   **C** - **C**hromosomal anomalies (Down's syndrome $\rightarrow$ Leukemia)
*   **R** - **R**etinoblastoma (Runs in siblings/children)
*   **A** - **A** Blood Group (Predisposes to Gastric/Stomach cancer)
*   **B** - **B**reast & **B**owel (Colon) cancers (Familial polyposis coli; 10-25% of cases have genetic links)

---

#### 🩺 Clinical Relevance & Public Health Application
*   **Targeted DNA Screening:** Mapping the human genome and identifying specific susceptibility genes allows for targeted DNA screening tests (e.g., for breast cancer).
*   **Proactive Chemoprevention:** Identifying high-risk families enables clinicians to offer tailored advice on the chemoprevention of cancers long before the disease physically manifests.
*   **Genetic Counseling:** Prospective genetic counseling can be offered to families with a known history of inherited cancer syndromes, allowing for aggressive secondary prevention (frequent screening) and lifestyle modifications.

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
