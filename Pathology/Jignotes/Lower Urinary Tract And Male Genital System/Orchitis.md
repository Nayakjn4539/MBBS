---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 758
---

# Orchitis

### Definition and Overview

Orchitis is defined as the inflammatory involvement of the testis. When the inflammation also involves the epididymis, the condition is referred to as [[epididymo-orchitis]]. Because the epididymis is attached to the posterior body of the testis, infections frequently spread from one to the other, making combined involvement common. 

> [!warning] Diagram Alert
> Flowchart illustrating the spread of infection from the lower urinary tract to the epididymis and subsequently into the testis

### Etiological Classification

The common causes of orchitis can be broadly classified into:
1. **Bacterial (Pyogenic) Infections:** Often related to ascending infections like [[gonorrhea]] or non-specific [[Treatment of Urinary Tract Infections|urinary tract infections]].
2. **Viral Infections:** Most classically associated with the [[mumps virus]] (an RNA virus).
3. **Granulomatous Infections:** Predominantly secondary to [[tuberculosis]].

**Mnemonic to remember causes of Orchitis:** **MUGS**
*   **M**umps virus
*   **U**rinary tract infections (E. coli, Pseudomonas)
*   **G**onorrhea 
*   **S**econdary Tuberculosis

---

### Non-Specific Acute and Chronic Orchitis

#### Acute Orchitis
*   **Gross Pathology:** The affected testicle is firm, tense, swollen, and congested. In cases of severe bacterial infection (especially gonococcal infection), there may be the formation of multiple [[abscesses]].
*   **Microscopic Features:** Characterized by marked [[congestion]] and [[edema]]. There is a diffuse inflammatory infiltrate composed of [[Leukocyte Classification#Neutrophils|neutrophils]], [[lymphocytes]], plasma cells, and [[macrophages]]. Frank neutrophilic abscesses may be observed.

#### Chronic Orchitis
*   **Gross Pathology:** Usually characterized by a variable degree of [[atrophy]] and [[fibrosis]]. 
*   **Microscopic Features:** Shows focal or diffuse [[chronic inflammation]]. Progressive scarring leads to the disappearance of seminiferous tubules and the destruction of the interstitial Leydig cells. 
*   **Clinical Consequence:** Advanced chronic cases typically result in permanent sterility.

---

### Mumps Orchitis

Mumps orchitis is a transient, yet potentially destructive, inflammation of the testis caused by the mumps virus spreading via the blood from the respiratory epithelium and [[salivary glands]]. 
*   **Pathogenesis:** Because the testis is tightly enclosed within the rigid tunica albuginea, the rapid parenchymal swelling can severely compromise the local [[Waldeyer's ring#Blood Supply|blood supply]]. 
*   **Gross Pathology:** The testis becomes markedly swollen due to edema and focal hemorrhages. The compromised vascular supply frequently causes areas of [[infarction]].
*   **Microscopic Features:** Characterized by dense mononuclear cell infiltration.
*   **Complications:** Healing occurs via scarring and [[testicular atrophy]]. This carries a significant risk of sterility, especially when the infection affects teenagers and adults.

---

### Tuberculous Epididymo-orchitis

Tuberculous epididymo-orchitis is almost always secondary to tuberculosis elsewhere in the body (such as [[Tuberculosis#Pulmonary Tuberculosis|pulmonary tuberculosis]] or genitourinary tuberculosis) and typically begins in the epididymis before spreading directly to the testis.

*   **Gross Pathology:** The tissue shows discrete, yellowish areas of caseation necrosis. Extensive destruction can lead to the formation of chronic discharging sinuses on the scrotal skin. Healing typically occurs through fibrous scarring and calcification.
*   **Microscopic Features:** 
    *   Demonstrates typical tuberculous granulomas (tubercles).
    *   Tubercles are composed of modified macrophages called epithelioid cells, a peripheral mantle of lymphocytes, and occasional multinucleate giant cells (e.g., Langhans giant cells).
    *   A central core of caseation necrosis is the hallmark.
    *   Numerous acid-fast bacilli can be identified using the [[National Tuberculosis Elimination Program|Ziehl-Neelsen stain]].

> [!warning] Diagram Alert
> Microscopic drawing comparing normal seminiferous tubules with the destructive granulomatous inflammation seen in tuberculous orchitis

---

### Clinicopathological Comparison of Orchitis Types

| Feature | Acute Pyogenic Orchitis | Mumps Orchitis | Tuberculous Orchitis |
| :--- | :--- | :--- | :--- |
| **Primary Etiology** | Gonococcus, E. coli, Staphylococci | Mumps virus | [[Mycobacterium tuberculosis]] |
| **Initial Site** | Varies, often ascending | Hematogenous to testis | Epididymis then testis |
| **Gross Appearance** | Swollen, tense, multiple abscesses | Swollen, focal hemorrhages, infarction | Yellowish, caseation necrosis, discharging sinuses |
| **Microscopy** | Neutrophils, edema, plasma cells | Mononuclear cell infiltration | Epithelioid cells, Langhans giant cells, granulomas |
| **Major Sequelae** | Fibrosis, potential sterility | Testicular atrophy, high risk of sterility in teens | Severe destruction, calcification, scrotal sinuses |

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
