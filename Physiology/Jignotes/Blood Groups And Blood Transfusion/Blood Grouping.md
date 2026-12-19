---
status: pending
tags: []
subject: Physiology
topic: Blood Groups And Blood Transfusion
up: 444
---

# Blood Grouping

Blood groups are determined by the presence or absence of specific surface structures on the red blood cell membrane, which are recognized as antigens by the immune system. These surface structures form the physiological basis of blood compatibility and [[Cross Matching and Principles of Blood Transfusion|blood transfusion]].

#### Fundamental Terminology
*   **Agglutinogens**: The [[blood group antigens]] present on the surface of the red cell membrane.
*   **Agglutinins**: The corresponding [[antibodies]] present in the [[Blood|blood plasma]] that react against foreign agglutinogens, leading to clumping or agglutination of red blood cells.

### Landsteiner's Law
The core principle governing blood grouping and transfusion compatibility is based on Landsteiner's law, which states:
1. If a specific blood group antigen is present on the surface of the red blood cell, the corresponding [[antibody]] must be absent in the plasma.
2. If a specific blood group antigen is absent on the surface of the red blood cell, the corresponding antibody may or may not be present in the plasma.

### The [[ABO Blood Group System]]
The ABO system is the most immunologically active and critical blood group system for blood transfusion. It is determined by the presence or absence of **Antigen A** and **Antigen B** on the red blood cells. 

The expression of these antigens divides human blood into four major groups:
1.  **Group A**: Contains Antigen A on the red cell and Anti-B antibodies in the plasma. (Subdivided into A1 antigen and A2 antigen subtypes).
2.  **Group B**: Contains Antigen B on the red cell and Anti-A antibodies in the plasma.
3.  **Group AB**: Contains both Antigen A and Antigen B on the red cell with neither antibody in the plasma.
4.  **Group O**: Lacks both Antigen A and Antigen B on the red cell, but contains both Anti-A antibodies and Anti-B antibodies in the plasma.

| Blood Type | Agglutinogens (on RBC) | Agglutinins (in Plasma) | Approximate Frequency (%) |
| :--- | :--- | :--- | :--- |
| **Type O** | None | Anti-A, Anti-B | 45% |
| **Type A** | A | Anti-B | 41% |
| **Type B** | B | Anti-A | 10% |
| **Type AB**| A and B | None | 4% |
*(Note: Frequencies reflect the typical distribution in the United States)*

> [!warning] Diagram Alert
> structure of red blood cell showing a and b antigens on the surface and corresponding antibodies in plasma for all four abo blood groups

> **Mnemonic for Transfusion Basics:**
> *   **Type O**: Has zer**O** antigens. It is the Universal d**O**nor.
> *   **Type AB**: Has **A**ll **B**oth antigens. It is the Universal recipient.

### The H Antigen and Bombay Blood Group
The formation of A and B antigens depends on a precursor substance known as the **H antigen**.
*   The H antigen is controlled by the **FUT1 gene** (H gene) located on chromosome 19.
*   Individuals of Group O possess high amounts of H antigen because it is not converted into A or B antigens.

**Bombay Blood Group (Phenotype Oh):**
*   A rare genetic mutation where individuals completely lack the H gene (FUT1).
*   Because the basic precursor cannot be converted into H substance, they subsequently fail to form either A or B antigens, even if they possess the genes for them.
*   **Routine Testing:** Appears as Group O during standard ABO typing because A and B antigens are absent.
*   **Key Difference:** Their plasma contains Anti-A antibodies, Anti-B antibodies, AND **Anti-H antibodies**. 
*   **Transfusion Rule:** They can ONLY receive blood from another Bombay blood group individual, otherwise severe hemolysis occurs.

> [!warning] Diagram Alert
> flowchart showing the conversion of precursor substance to h substance and then to a and b antigens highlighting the missing enzymatic step in bombay blood group

### The Rh Blood Group System
The Rh system contains highly immunogenic antigens, most notably the **D antigen**. 
*   **Rh Positive**: Possess the D antigen (approx. 85% of population).
*   **Rh Negative**: Lack the D antigen (approx. 15% of population).
*   Unlike the ABO system, anti-Rh antibodies do not develop spontaneously; they require prior exposure (sensitization) to Rh-positive blood through transfusion or pregnancy.
*   **[[Erythroblastosis Fetalis]]**: Occurs when an Rh-negative mother carries an Rh-positive [[Human Chorionic Gonadotropin|fetus]], leading to maternal antibodies crossing the placenta and causing hemolysis of fetal red blood cells.

### Other Minor Blood Group Systems
There are more than 30 known blood group systems comprising about 400 antigens. Although many are primarily cold-reacting and clinically less significant, several have distinct medical importance:
1.  **Lewis System (Lea and Leb):** Antigens are produced in the plasma and absorbed onto [[red cells]]; they serve as receptors for *[[Helicobacter Pylori]]*.
2.  **Duffy System (Fy):** The Duffy antigens serve as [[cellular receptors]] for the malaria parasite *[[Malaria|Plasmodium vivax]]*. Absence of this [[antigen]] provides resistance to vivax malaria.
3.  **MNS System**, **Kell System**, **P System**, and **Lutheran System**: Carry occasional medicolegal importance and can be implicated in rare transfusion reactions.

### Clinical Significance and Disease Associations
Red cell antigens serve various physiological roles beyond transfusion compatibility, including acting as surface receptors, determining susceptibility to infections, and having associations with specific clinical disorders:

| Blood Group Feature | Associated Disease / Condition |
| :--- | :--- |
| **Blood Group A** | Higher risk for Carcinoma of stomach, [[salivary glands]], and colon; [[Pernicious anemia]]; Coronary thrombosis. |
| **Blood Group O** | Higher risk for [[Peptic Ulcer Disease\|Peptic ulcer]] disease; [[Typhoid fever]]. |
| **Lewis Antigen (Le)** | Associated with [[Sjögren syndrome]]. |
| **Absence of Duffy Antigen (Fy a/b)** | Provides resistance against *Plasmodium vivax malaria*. |
| **Absence of Kx Antigen** | Associated with Hereditary Acanthocytosis. |
| **Rh null phenotype** | Associated with Hereditary stomatocytosis and hemolytic anemia. |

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
