---
status: pending
tags: []
subject: Microbiology
topic: Respiratory System
up: 564
---

# Bronchiolitis

### Bronchiolitis caused by Respiratory Syncytial Virus (RSV)

**Bronchiolitis** is an acute viral inflammation of the smaller airways, known as the **bronchioles**. It is the most common **lower respiratory tract infection** in children below 1 year of age. **[[Respiratory syncytial virus]]** (RSV) is the major **viral respiratory tract pathogen** in the pediatric population and accounts for 40% to 80% of all **bronchiolitis** infections. 

#### Etiology and Virology
RSV is a highly contagious virus that specifically targets the **respiratory epithelium**.

| **Viral Feature** | **Description** |
| :--- | :--- |
| **Family / Subfamily** | **Paramyxoviridae** / **Pneumovirinae**. |
| **Genome** | Nonsegmented, negative-strand **RNA genome**. |
| **Structure** | Spherical and enveloped. |
| **Surface Proteins** | Contains an **envelope protein** for attachment and a **[[fusion protein]]** (F protein) for viral entry. |
| **Enzyme Activity** | Unlike other members of its family (e.g., parainfluenza), RSV lacks **neuraminidase activity**. |

> [!warning] Diagram Alert
> Schematic representation of Respiratory Syncytial Virus (RSV) showing the viral envelope, negative-strand RNA genome, and surface fusion and attachment proteins

#### Epidemiology and Transmission
*   **Target Population:** Primarily affects **infants** and **young children** (typically under 2 years of age). It is the most important cause of **bronchiolitis** in this age group.
*   **Other Populations:** Can also cause **[[pneumonia]]** in young children, an **influenza-like syndrome** in adults, and severe **bronchitis** with **pneumonia** in older adults.
*   **Transmission:** Spread occurs via **respiratory droplets** or by contaminated hands transferring the virus to the nose or mouth. Repeated infections are common.

#### Pathogenesis
RSV strictly confines itself to the respiratory system; it *does not* spread systemically.
1.  **Entry and Incubation:** The virus is inoculated into the respiratory tract. The **[[Epidemiology of malaria. Add a note on Nation Programme on Malaria#Incubation Period|incubation period]]** is typically 3 to 5 days.
2.  **Viral Adherence:** The virus uses its surface proteins to attach to and fuse with the **[[Simple diffusion|epithelial cells]]** of the respiratory tract.
3.  **Airway Inflammation:** Infection leads to necrosis of the bronchiolar epithelium, submucosal edema, and the formation of plugs consisting of mucus and cellular debris.
4.  **Airway Obstruction:** These plugs occlude the smaller **bronchioles**, resulting in the classic signs of respiratory distress.

#### Clinical Features
The presentation of **RSV bronchiolitis** begins with mild upper respiratory symptoms and rapidly progresses to lower respiratory distress:
*   **Initial Symptoms:** **Rhinorrhea** (running nose) and **[[fever]]**.
*   **Progression:** **Cough**, **[[Common Respiratory symptoms#Wheezing|wheezing]]**, and **[[Common Respiratory symptoms#Dyspnea|dyspnea]]**.
*   **Severe Signs:** Acute **[[Respiratory distress syndrome|respiratory distress]]** due to airway occlusion.

*Mnemonic for RSV Bronchiolitis Features:* **RSV**
*   **R**espiratory droplets (mode of transmission) / **R**hinorrhea (early sign) / **R**ibavirin (treatment)
*   **S**maller airways (bronchioles) / **S**econd year of life (most cases < 2 years old)
*   **V**iral RNA (negative-sense) / no **V**accine available

#### Laboratory Diagnosis
While often diagnosed clinically during epidemics, definitive laboratory identification is critical, especially for hospitalized patients.
*   **Chest X-ray:** Typically demonstrates **peri-bronchial thickening**.
*   **Viral Isolation:** Culturing the virus from **nasopharyngeal secretions** (e.g., using nasal washes or aspirates).
*   **Antigen Detection:** Rapid detection of **viral antigen** using **[[Enzyme-Linked Immunosorbent Assay|ELISA]]** techniques on nasopharyngeal specimens.
*   **Molecular Methods:** Detection of **viral RNA** using **[[Dengue|RT-PCR]]** (Reverse Transcription Polymerase Chain Reaction) is highly sensitive and specific.

> [!warning] Diagram Alert
> Chest X-ray of an infant with RSV bronchiolitis illustrating bilateral peri-bronchial thickening and hyperinflation

#### Treatment and Prevention
*   **Supportive Care:** Mainstay of treatment (hydration, oxygenation, and airway clearance).
*   **Antiviral Therapy:** The only specific treatment available is **[[Ribavirin]]**, which is administered by **aerosol**; however, it is generally considered to be of only moderate benefit.
* **Monoclonal antibody**: Nirsevimab and palivizumab
*   **Prevention:** 
    *   Strict **handwashing** and avoiding contact with infected individuals are the primary preventive measures.
    *   Currently, there is no **vaccine** available to prevent **RSV infection**.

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
