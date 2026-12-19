---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1043
---

# Brain Abscess

### Definition
A brain abscess is a localised area of suppurative inflammation and liquefactive necrosis within the brain parenchyma, which is almost always caused by a bacterial infection. It acts as an intracranial space-occupying lesion.

### Etiology and Routes of Infection
The causative microorganisms (usually pyogenic bacteria, but sometimes fungi or protozoa in immunocompromised hosts) reach the brain tissue via three primary routes:

1.  **Local Extension (Contiguous Spread):** This is the most common route. Infections from adjacent structures erode into the cranial cavity.
    *   *Examples:* [[Otitis media]], mastoiditis, paranasal sinusitis, and dental infections.
2.  **Haematogenous Spread:** Occurs from a primary distant focus of infection traveling through the bloodstream.
    *   *Examples:* Acute endocarditis, [[bronchiectasis]], suppurative lung diseases, and cyanotic congenital heart diseases (where right-to-left shunts bypass pulmonary filtration).
3.  **Direct Implantation:** Introduction of organisms directly into the central nervous system.
    *   *Examples:* Penetrating skull injuries, compound fractures, or iatrogenic introduction during neurosurgical procedures.

> **Mnemonic for Routes of Infection:**
> Think of the brain getting "**HED**" trauma from bacteria!
> **H**aematogenous spread
> **E**xtension from local sites
> **D**irect implantation

> [!warning] Diagram Alert
> flowchart showing the three main routes of bacterial entry leading to the formation of a brain abscess

### Common Anatomic Locations
A brain abscess can occur anywhere, but the distribution frequently reflects the source of the infection:
*   **Cerebral hemispheres:** The most common overall location (e.g., frontal or temporal lobes frequently affected following sinusitis or otitis media).
*   **[[Cerebellum]]:** Often secondary to middle ear or mastoid infections.
*   **[[Basal ganglia]]:** Less frequent, usually secondary to haematogenous spread.

### Clinical Features
Patients generally present with signs of an intracranial mass lesion and systemic infection. There is often a history of reactivation at the primary infectious site just before cerebral symptoms begin.

*   **H**eadache (severe, worsening, and often localized)
*   **E**mesis (Vomiting, often projectile due to raised intracranial pressure)
*   **A**ltered mental status or lethargy
*   **D**eficits (Focal neurological deficits depending on the exact location of the abscess)
*   **S**eizures (focal or generalized) and Spiking fevers

*(Hint: Remember the **HEADS** up for Brain Abscess symptoms!)*

### Morphologic Features
The pathology of a brain abscess evolves over time, typically starting as a localized cerebritis (inflammation) and eventually maturing into a well-encapsulated cavity.

#### Gross Appearance
*   **Early stage:** The affected area is soft, swollen, and poorly defined, showing hyperaemia and petechial haemorrhages. 
*   **Late stage:** A distinct, well-circumscribed cystic mass develops. It features a central area of necrotic pus surrounded by a distinct, firm fibrous capsule. The surrounding white matter exhibits prominent cerebral oedema.

#### Microscopic Appearance
Histologically, a mature brain abscess is characterized by distinct concentric zones from the center to the periphery:

| Zone Level | Microscopic Features | Description |
| :--- | :--- | :--- |
| **Zone 1 (Inner)** | **Liquefactive necrosis** | The central core is filled with necrotic cellular debris, dead polymorphonuclear neutrophils, and pus. |
| **Zone 2** | **Inflammatory Infiltrate** | A thick rim of acute inflammatory cells and chronic inflammatory cells (macrophages, lymphocytes, and plasma cells) surrounding the necrotic center. |
| **Zone 3** | **Fibrous capsule** | Formed by proliferating [[Scleroderma\|fibroblasts]] and prominent neovascularisation (granulation tissue). Note: The capsule is usually thinner on the ventricular side, making it prone to rupture inwards. |
| **Zone 4 (Outer)** | **Reactive Gliosis** | The outermost zone consists of proliferating astrocytes (reactive fibrillary gliosis), septic thrombosis of small vessels, and marked interstitial oedema in the adjacent normal brain parenchyma. |

> [!warning] Diagram Alert
> illustration of the four concentric microscopic zones of a mature brain abscess

### Cerebrospinal Fluid (CSF) Findings
Lumbar puncture in the setting of a suspected brain abscess is generally **contraindicated** due to the high risk of brain herniation from raised intracranial pressure. However, if CSF is analyzed, it typically shows:
*   Raised CSF pressure
*   Mild to moderate pleocytosis (mixed neutrophils and lymphocytes)
*   Elevated CSF proteins
*   Normal CSF glucose concentration (unless the abscess has ruptured into the ventricles, causing frank purulent meningitis).

### Complications
*   **Brain herniation:** Due to progressive mass effect and surrounding oedema.
*   **Ventriculitis:** Rupture of the abscess wall into the ventricular system, leading to a sudden, often fatal, clinical deterioration.
*   **Meningitis:** Seeding of the leptomeninges with bacteria.
*   **Focal neurological deficits:** Permanent damage due to localized destruction of the brain tissue or resulting cystic infarct.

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
