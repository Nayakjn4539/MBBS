---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 627
---

# Congenital Zika virus

*Please note: The provided sources only establish that the [[Zika virus]] is an Arbovirus belonging to the [[Dengue\|Flavivirus]] family, and is transmitted by the [[Medical Entomology Mosquitoes|Aedes aegypti]] mosquito. The detailed clinical, diagnostic, and pathogenic information regarding Congenital Zika virus syndrome includes information from outside of the given sources. You may want to independently verify this information.*

### **Virology and Transmission**
*   **Viral Characteristics**: Zika virus is a single-stranded, positive-sense RNA virus.
*   **Family**: It belongs to the Flaviviridae family (the same group as [[Dengue virus]], [[Hepatitis C|Hepatitis C virus]], and Yellow fever virus).
*   **Vector**: It is primarily transmitted to humans through the bite of an infected Aedes aegypti mosquito.
*   **Other Modes of Transmission**: Sexual contact, [[Cross Matching and Principles of Blood Transfusion|blood transfusion]], and vertical transmission (mother-to-fetus), which is the cause of Congenital Zika syndrome.

### **Pathogenesis of Congenital Infection**
*   **Transplacental Spread**: The virus successfully crosses the placenta during maternal viremia. The highest risk of severe fetal anomalies occurs when the mother is infected during the first trimester of pregnancy.
*   **Viral Tropism**: Zika virus has a uniquely high affinity for neural progenitor cells in the developing fetal brain.
*   **Mechanism of Damage**: Once inside the fetal brain, the virus induces cellular apoptosis and down-regulates neurogenesis. This directly impairs the migration and replication of neurons, leading to severe destruction of brain tissue and restricted skull growth.

> [!warning] Diagram Alert
> flowchart showing transmission from mosquito bite to maternal viremia to transplacental spread to fetal neural progenitor cell destruction

### **Clinical Features: Congenital Zika Syndrome**
The syndrome is characterized by a unique pattern of severe birth defects that goes beyond simple microcephaly. 

| Clinical Category | Key Manifestations |
| :--- | :--- |
| **Neurological** | Severe [[Congenital Toxoplasmosis\|microcephaly]] (frequently presenting with a partially collapsed skull), hypertonia, spasticity, hyperreflexia, severe irritability, and [[seizures]]. |
| **Brain Imaging** | Subcortical intracranial calcifications, ventriculomegaly, cortical thinning, and lissencephaly (smooth brain appearance). |
| **Ocular** | Macular scarring, focal pigmentary retinal mottling, microphthalmia, and optic nerve abnormalities. |
| **Musculoskeletal** | Congenital contractures (e.g., arthrogryposis, [[Congenital Clubfoot\|clubfoot]]), and a marked limitation of range of motion. |

### **Laboratory Diagnosis**
*   **Molecular Methods**: The most definitive diagnostic tool is the detection of viral RNA via Real-time PCR (Polymerase Chain Reaction) in maternal serum, urine, or [[amniotic fluid]]. 
*   **Serology**: Detection of IgM antibodies via [[Enzyme-Linked Immunosorbent Assay|ELISA]] (Enzyme-Linked Immunosorbent Assay). 
    *   *Diagnostic Challenge*: Cross-reactivity frequently occurs with other Flaviviruses (especially Dengue virus), meaning a positive ELISA often requires confirmation via a plaque reduction neutralization test (PRNT).
*   **Fetal Imaging**: Fetal [[ultrasonography]] is utilized to detect early signs of microcephaly and characteristic intracranial calcifications.

> [!warning] Diagram Alert
> ultrasound image comparing a normal fetal brain with a microcephalic fetal brain showing prominent subcortical intracranial calcifications

### **Prevention and Management**
*   **Treatment**: There is currently no specific antiviral therapy or vaccine available for Zika virus infections. Management is purely supportive and relies on multidisciplinary pediatric care for affected infants.
*   **Prevention**: The cornerstone of prevention relies on aggressive vector control (eradicating Aedes aegypti mosquito breeding sites) and personal protection (using mosquito repellents, wearing long sleeves, and advising pregnant women to avoid travel to endemic areas).

### **Mnemonic for Congenital Zika Syndrome**
To remember the classic triad and features of the syndrome, remember **ZIKA**:
*   **Z** - **Z**ero specific antiviral treatment or vaccine
*   **I** - **I**ntracranial calcifications (subcortical)
*   **K** - **K**inked joints (arthrogryposis / congenital contractures)
*   **A** - **A**bnormal head (microcephaly with collapsed skull)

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
