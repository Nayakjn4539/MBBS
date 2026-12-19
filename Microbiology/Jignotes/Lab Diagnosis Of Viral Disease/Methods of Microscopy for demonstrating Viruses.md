---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Viral Disease
up: 178
---

### Methods of Microscopy for Demonstrating Viruses

Due to their minute size (typically ranging from 20 to 300 nm in diameter), viruses cannot be distinctly visualized using a standard light microscope. Thus, the demonstration of virus particles or their cellular effects relies on specialized microscopy techniques, including electron microscopy, fluorescent microscopy, and the observation of [[Pathogenesis of Viral Infections#Inclusion Bodies|inclusion bodies]] via light microscopy. 

#### 1. Electron Microscopy (EM)
Electron microscopy is employed for the rapid detection of viruses in clinical samples, and is particularly useful for identifying non-cultivable viruses. It utilizes a beam of electrons with a wavelength of approximately 0.005 nm, which grants a highly superior resolving power of about 0.1 nm.

*   **Specimen Preparation:** The clinical specimens are negatively stained using potassium phosphotungstate and then scanned under the [[electron microscope]].
*   **Morphological Identification:** Viruses can be presumptively identified based on their distinct geometric appearances. 
    *   **[[Rabies virus]]:** Bullet-shaped.
    *   **[[Acute Diarrhoeal Diseases|Rotavirus]]:** Wheel-shaped.
    *   **Coronavirus:** Petal-shaped peplomers.
    *   **[[Adenovirus]]:** Space vehicle-shaped.
    *   **Astrovirus:** Star-shaped peplomers.
*   **Clinical Applications:** 
    *   *Gastroenteritis:* Detection of Rotavirus, Adenovirus, Astrovirus, and Calicivirus directly from feces.
    *   *Vesicular rashes:* Detection of [[Herpes simplex virus]] and [[Varicella-zoster virus]] from vesicular fluid.
    *   *[[Acute Bacterial Meningitis|Meningitis]]:* Detection of [[enteroviruses]] and [[mumps virus]] from [[cerebrospinal fluid]].
*   **Drawbacks:** The technique is highly expensive and carries a low sensitivity, requiring a detection threshold of at least $10^7$ virions/mL to yield a positive result. The specificity is also generally low.

> **Mnemonic to remember Viral Shapes under EM:**
> *A **Starry** **Space Vehicle** **Rotates** like a **Wheel**, while the **Crowned** King shoots a **Bullet**.*
> *   **Starry** = Astrovirus
> *   **Space Vehicle** = Adenovirus
> *   **Rotates like a Wheel** = Rotavirus
> *   **Crowned** = Coronavirus 
> *   **Bullet** = Rabies virus

> [!warning] Diagram Alert
> schematic diagram illustrating the different morphological shapes of viruses as seen under an electron microscope

#### 2. Immuno-electron Microscopy
This technique was developed to overcome the low sensitivity and specificity of standard electron microscopy. 
*   **Principle:** A specific antiviral antibody is added to the clinical specimen. This causes the virus particles to aggregate. 
*   **Procedure:** The aggregated complexes are centrifuged, and the resulting sediment is negatively stained and viewed under the electron microscope.

#### 3. Fluorescent Microscopy
The direct immunofluorescence technique (Direct-IF) is widely used to detect viral particles and viral antigens directly within clinical samples. 
*   **Principle:** The specimen is mounted on a slide, stained with specific antiviral antibodies tagged with a fluorescent dye, and viewed under a [[fluorescent microscope]].
*   **Clinical Applications:**
    *   Rapid diagnosis of rabies virus antigen from skin biopsies (nape of the neck) and corneal smears.
    *   **Syndromic approach** for respiratory infections by utilizing specific antibodies to detect [[influenza virus]], rhinoviruses, [[respiratory syncytial virus]], and adenoviruses.
    *   Detection of adenovirus from conjunctival smears.

#### 4. Light Microscopy
While intact virions cannot be seen, light microscopy is highly valuable for detecting virus-induced morphological changes within host cells.

##### A. Detection of Inclusion Bodies
Certain viruses induce the formation of inclusion bodies—aggregates of virions or viral proteins that alter the staining properties of the host cell. They have distinct sizes, shapes, and locations (either in the host cell cytoplasm, [[nucleus]], or both) which aid in diagnosis.

**Table: Characteristic Inclusion Bodies in Viral Infections**

| Virus | Location of Inclusion Body | Name / Appearance |
| :--- | :--- | :--- |
| **Herpes simplex virus** | Intranuclear (Cowdry Type A) | Lipschutz bodies |
| **[[Cytomegalovirus#Cytomegalovirus\|Cytomegalovirus]]** | Intranuclear & Intracytoplasmic | Owl's eye appearance |
| **Yellow fever virus** | Intranuclear | Torres bodies |
| **Rabies virus** | Intracytoplasmic | Negri bodies |
| **[[Measles virus]]** | Intranuclear & Intracytoplasmic (within multinucleated giant cells) | Warthin-Finkeldey cells |
| **Poxvirus** | Intracytoplasmic | Guarneri bodies |

> [!warning] Diagram Alert
> microscopic view contrasting intranuclear inclusion bodies and intracytoplasmic inclusion bodies within host cells

##### B. Immunoperoxidase Staining
*   **Principle:** Tissue sections or cells coated with viral antigens are stained using antibodies tagged with horseradish peroxidase.
*   **Procedure:** After adding [[Hydrogen Peroxide as Disinfectant|hydrogen peroxide]] and a coloring agent (such as a benzidine derivative), a color complex is formed that can be easily visualized under the light microscope.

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
