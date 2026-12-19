---
status: pending
tags: []
subject: Microbiology
topic: Respiratory System
up: 549
---

# Mycoplasma Pneumoniae

### General Characteristics of Mycoplasma pneumoniae

*   **Size and Shape:** It is the smallest known free-living, self-replicating prokaryotic cell (0.1 - 0.3 µm). Because of its small size, it can easily pass through standard bacteriologic filters. It is highly pleomorphic (can alter its shape) and appears neither as distinct rods nor cocci.
*   **Cell Envelope:** It completely lacks a peptidoglycan cell wall. Instead, it is enclosed only by a [[plasma membrane]].
*   **Membrane Composition:** The [[cell membrane]] uniquely contains a lipid bilayer with sterols, which it must acquire from the host or culture medium for growth and stability.
*   **Staining:** Because it lacks a cell wall, it stains poorly or not at all with a standard Gram stain.

---

### Pathogenesis and Virulence Factors

Mycoplasma pneumoniae is an obligate human pathogen transmitted primarily via respiratory droplets. The pathogenesis is heavily dependent on specific structural features and toxins.

*   **P1 Cytoadhesin:** A specialized membrane-associated protein concentrated at the tip of the organism. It binds tightly to sialic acid-rich glycolipids located on the surface of ciliated bronchial epithelial cells.
*   **Ciliostasis:** Once attached, the organism grows closely along the luminal surface and inhibits normal ciliary action. Eventually, this leads to the desquamation of the respiratory mucosa and induces an intense [[Termination of Acute Inflammatory Response|inflammatory response]] involving [[lymphocytes]] and mononuclear cells.
*   **Exotoxin Production:** It produces a toxin similar to pertussis toxin (an adenosine diphosphate-ribosylase), which causes extensive vacuolization and host cell death.

> [!warning] Diagram Alert
> schematic drawing showing Mycoplasma pneumoniae attaching to ciliated bronchial epithelial cells via the P1 cytoadhesin, leading to loss of cilia and mucosal desquamation

---

### Clinical Manifestations

Infection with Mycoplasma pneumoniae is most prevalent in older children and young adults (6 to 20 years old), often occurring in outbreaks within close-contact environments like schools, military bases, and summer camps.

**1. Respiratory Tract Infections**
*   **Upper Respiratory Tract Infections (URTI):** Most common presentation. Manifests as pharyngitis, tracheobronchitis, or occasionally nonpurulent [[otitis media]].
*   **Primary Atypical Pneumonia:** Also known as **walking pneumonia**. 
    *   *Onset:* Gradual, with an incubation period of 2-4 weeks.
    *   *Symptoms:* Unrelenting headache, fever, chills, malaise, and a dry, hacking, scantily productive cough. 
    *   *Imaging:* Chest radiographs typically reveal patchy, diffuse bronchopneumonia with thickened bronchial markings and interstitial infiltrates involving one or more lobes. X-ray abnormalities often look worse than the patient's physical symptoms suggest.

**2. Extrapulmonary Complications**
Although primarily a respiratory pathogen, it can disseminate or trigger immune-mediated systemic effects:
*   **Hematologic:** Mild hemolytic anemia associated with the production of cold agglutinins (IgM antibodies that bind red blood cells at cold temperatures).
*   **Dermatologic:** Rashes, classically [[erythema multiforme]] or [[Stevens-Johnson syndrome]].
*   **Neurologic:** [[Central nervous system]] disturbances, such as [[Acute Bacterial Meningitis|meningoencephalitis]].

#### Table: Typical vs. Atypical Pneumonia
| Feature | Typical Pneumonia (e.g., Streptococcus pneumoniae) | Atypical Pneumonia (e.g., Mycoplasma pneumoniae) |
| :--- | :--- | :--- |
| **Onset** | Sudden, acute | Gradual, insidious |
| **Cough** | Productive (purulent/rusty sputum) | Dry, hacking, non-productive |
| **Systemic Symptoms** | High fever, shaking chills | Unrelenting headache, myalgia, mild fever |
| **Radiographic findings** | Lobar consolidation | Patchy, diffuse interstitial infiltrates |

---

### Laboratory Diagnosis

Diagnosing Mycoplasma pneumoniae is challenging due to its fastidious nature and lack of a cell wall. 

**1. Specimen Collection**
*   Throat swabs, nasopharyngeal aspirates, or bronchoalveolar lavage fluid. Sputum is scanty and often heavily contaminated with normal flora.

**2. Microscopy**
*   Direct microscopic examination is of limited value. The organism lacks a cell wall and does not take up Gram stain.

**3. Culture**
*   **Media:** Requires highly complex, enriched media supplemented with horse serum (to provide sterols) and penicillin (to inhibit normal bacterial flora). Examples include PPLO agar (Pleuropneumonia-like organism) and Hayflick modified medium.
*   **Appearance:** Slow growing (takes 1-3 weeks). Under a microscope, colonies have a characteristic **fried egg appearance** (a dense central core penetrating the agar surrounded by a lighter, spreading periphery).

**4. Serology and Immunological Tests**
*   **Cold Agglutination Test:** A non-specific test detecting IgM autoantibodies that agglutinate human erythrocytes at 4°C. Positive in about 50% of cases.
*   **Streptococcus MG test:** Detects cross-reacting antibodies.
*   **Specific Tests:** Complement fixation test, indirect immunofluorescence, and [[Enzyme-Linked Immunosorbent Assay|ELISA]] (detecting antibodies to the P1 antigen). A fourfold rise in antibody titer between acute and convalescent sera is diagnostic.

**5. Molecular Methods**
*   **[[Molecular Diagnostics|Polymerase chain reaction]] (PCR):** The most sensitive and specific modality, targeting the 16S rRNA gene or the P1 adhesin gene.

---

### Treatment and Management

Because Mycoplasma pneumoniae entirely lacks a peptidoglycan cell wall, all beta-lactam antibiotics (such as [[penicillins]], cephalosporins, and carbapenems) and glycopeptides (like [[vancomycin]]) are completely ineffective. 

Treatment relies on antibiotics that inhibit protein or DNA synthesis:
1.  **Macrolides:** [[Azithromycin]] or [[erythromycin]] (Drug of choice, especially in children and pregnant women).
2.  **[[Tetracyclines]]:** [[Doxycycline]] (Used in adults).
3.  **[[Fluroquinolones|Fluoroquinolones]]:** [[Levofloxacin]] or [[moxifloxacin]] (Alternative agents for adults).

---
### 🧠 Mnemonic to Remember Mycoplasma pneumoniae
**"No WALLs in the COLD, so WEAR A MAC"**
*   **No WALLs:** Lacks a cell wall (resistant to beta-lactams).
*   **COLD:** Produces cold agglutinins.
*   **WEAR A:** **W**alking pneumonia, **E**rythema multiforme, **A**typical pneumonia, **R**espiratory droplets.
*   **MAC:** Macrolides are the treatment of choice.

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
