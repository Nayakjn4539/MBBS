---
status: pending
tags: []
subject: Biochemistry
topic: Aromatic And Heterocyclic Amino Acid Metabolism
up: 533
---
# Hyperornithinemia-Hyperammonemia-Homocitrullinuria Syndrome

### Definition and Genetics
**Hyperornithinemia-Hyperammonemia-Homocitrullinuria syndrome** (commonly referred to as **HHH syndrome**) is a rare, autosomal recessive inborn error of metabolism. 
*   **Gene Defect:** It is caused by a mutation in the **ORNT1 gene**.
*   **Defective Protein:** This gene encodes the **mitochondrial membrane ornithine permease** (also known as the **ornithine-citrulline antiporter**).
*   **Core Pathology:** The mutation leads to a failure in importing **cytosolic ornithine** into the **mitochondrial matrix**, which is a crucial step for the proper functioning of the **[[Urea Cycle|urea cycle]]**.

> [!warning] Diagram Alert
> Flowchart demonstrating the blocked transport of ornithine at the mitochondrial membrane, the subsequent cytosolic accumulation, and the alternate pathway where mitochondrial carbamoyl phosphate reacts with lysine to form homocitrulline

### Pathogenesis of the "HHH" Triad
The failure of the **ornithine transporter** disrupts the **urea cycle** and directly creates the three hallmark biochemical findings of the syndrome:

1.  **[[Hyperornithinemia]]**: Because **ornithine** cannot be transported into the mitochondria, it backs up and accumulates to high levels in the **[[cytosol]]** and subsequently in the blood.
2.  **[[Hyperammonemia]]**: The lack of mitochondrial **ornithine** deprives the **urea cycle** of its crucial acceptor molecule, rendering the cycle inoperable. As a result, toxic **[[ammonia]]** cannot be safely converted into urea and accumulates in the bloodstream.
3.  **Homocitrullinuria**: In the absence of its normal acceptor (ornithine), the accumulating mitochondrial **carbamoyl phosphate** seeks an alternative pathway. It aberrantly carbamoylates **[[lysine]]** instead, forming the abnormal metabolite **homocitrulline**. This metabolite is subsequently excreted in the urine, leading to homocitrullinuria.

### Clinical Features
Patients with **HHH syndrome** often present with neurological and developmental issues due to the toxic effects of **ammonia** on the central nervous system:
*   **Neurological Impairment:** Patients frequently exhibit **mental retardation**, **[[cerebellar ataxia]]**, and altered states of consciousness including **episodic coma**.
*   **Motor Defects:** A highly characteristic clinical presentation includes progressive **spastic diplegia** (stiffness in the lower extremities) accompanied by a **scissoring gait**.
*   **General Urea Cycle Defect Symptoms:** Infants may also present with lethargy, vomiting, refusal to feed, and severe **encephalopathy** triggered by metabolic stress.

### Diagnosis
The diagnosis is typically established through metabolic screening and confirmed by genetic testing:
*   **Blood Amino Acid Profile:** Markedly elevated levels of plasma **ornithine** and **ammonia**.
*   **Blood Urea:** Reduced levels of **blood urea**, reflecting the halted **urea cycle**.
*   **Urine Organic Acids:** Detection of massive amounts of **homocitrulline** in the urine.

| Feature | Normal Physiology | HHH Syndrome Pathology |
| :--- | :--- | :--- |
| **Ornithine Transport** | Moves freely from cytosol to mitochondria | Blocked at the mitochondrial membrane |
| **Carbamoyl Phosphate Target** | Binds **ornithine** | Binds **lysine** (aberrant pathway) |
| **Resulting Product** | Citrulline | **Homocitrulline** |
| **Ammonia Fate** | Safely converted to urea | Accumulates in blood |

### Management 
Treatment parallels the general management of **urea cycle disorders** but with specific adjustments:
*   **Dietary Modification:** Strict **protein restriction** to minimize endogenous **ammonia** production.
*   **Ammonia Scavenging:** Administration of nitrogen scavenger drugs (such as **phenylbutyrate** or **sodium benzoate**) to provide alternate pathways for **ammonia** excretion.
*   **Supplementation:** Oral supplementation with **[[arginine]]** or **citrulline** can sometimes help prime the remaining functional components of the **urea cycle** and prevent secondary deficiencies.

*Mnemonic to remember the biochemical triad and defective gene:*
***"ORNT1 makes the 3 H's Run"***
* **H**igh Ornithine (Stuck outside the mitochondria)
* **H**igh Ammonia (Urea cycle stalled)
* **H**omocitrulline (Lysine takes the hit)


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
