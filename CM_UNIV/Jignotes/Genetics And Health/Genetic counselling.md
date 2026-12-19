---
status: pending
tags: []
subject: Community medicine
topic: Genetics And Health
up: 542
---

# Genetic Counselling

Genetic counselling is the most immediate and practical service that the field of genetics can render in medicine and surgery. It is the systematic process of offering guidance to improve the genetic constitution at an individual or family level. 

The primary target groups for genetic counselling include affected individuals, their family members, and any individuals known to be at risk of hereditary disorders. 

### **Components of Genetic Counselling**
A comprehensive genetic counselling session involves five essential steps:
1. **<u>C</u>**orrect diagnosis
2. **<u>E</u>**stimation of genetic risk
3. **<u>I</u>**nformation on the natural history and complications of the disease
4. **<u>P</u>**rognosis and the availability of treatment or palliative care
5. **<u>P</u>**revention and control measures

> **Mnemonic to remember the components:** 
> **<u>C</u>razy <u>E</u>lephants <u>I</u>nterrupt <u>P</u>rivate <u>P</u>arties!**
> (*<u>C</u>orrect diagnosis, <u>E</u>stimation, <u>I</u>nformation, <u>P</u>rognosis, <u>P</u>revention*)

---

### **Types of Genetic Counselling**

Genetic counselling is broadly classified into two categories based on the timeline of the intervention: **Prospective** and **Retrospective**.

| Feature | Prospective Genetic Counselling | Retrospective Genetic Counselling |
| :--- | :--- | :--- |
| **Definition** | Counselling offered to individuals/couples at risk *before* they develop symptoms or produce an affected child. | Counselling offered to couples reporting voluntarily *after* a hereditary disorder has already occurred in the family. |
| **Core Objective** | Allows for the *true prevention* of disease. | Focuses on pedigree profiling and preventing the disorder in future pregnancies. |
| **Methodology** | Identifies heterozygous carriers through screening procedures and explains the hazards to their offspring if they marry another heterozygote. | Evaluates the existing defect (e.g., in a previously born child) to calculate the exact risk of recurrence for future offspring. |
| **Common Indications** | High-risk communities for sickle cell anemia and thalassaemia. | Congenital abnormalities, mental retardation, psychiatric illnesses, and inborn errors of metabolism. |
| **Preventive Advice** | Discouraging inbreeding, endogamy, or heterozygous marriages. | Contraception, medical termination of pregnancy (abortion), or sterilization (depending on cultural attitudes). |

> [!warning] Diagram Alert
> Flowchart illustrating the pathway of a couple undergoing both Prospective Genetic Counselling (screening → marriage advice) and Retrospective Genetic Counselling (birth of affected child → pedigree analysis → future reproductive planning)

---

### **Marriage Guidance and Genetic Counselling**
Family welfare clinics play a vital role in integrating marriage guidance with genetic counselling. The core aims are:
* To ensure both partners have good health and no adverse hereditary traits.
* To heavily **discourage inbreeding or endogamy** (consanguineous marriages) to avoid the mating of two heterozygotes present in the same family tree, which significantly increases the risk of producing a homozygote with a recessive disease.
* To advise couples on whether a subsequent child should be produced if a recessive gene has already manifested in their first child. 

### **Clinical Relevance**
In clinical practice, WHO highly recommends establishing genetic counselling centers in regions where infectious and nutritional disorders have been successfully controlled, leaving genetic disorders (like thalassaemia and sickle cell anemia) as the primary public health burden. By actively identifying carriers (prospective) and strictly guiding couples who have already had an affected child (retrospective), the genetic burden of the community can be drastically reduced over successive generations.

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
