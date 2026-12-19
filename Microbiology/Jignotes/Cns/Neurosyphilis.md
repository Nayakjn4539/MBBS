---
status: pending
tags: []
subject: Microbiology
topic: Cns
up: 468
---

# Neurosyphilis

**Definition and Etiology**
*   **Neurosyphilis** is a severe complication of infection caused by the spirochete bacterium ***[[Treponema pallidum]]***, directly affecting the [[Central Nervous System]] (CNS).
*   Although traditionally classified as a manifestation of [[Syphilis|tertiary syphilis]] (or late syphilis), the actual invasion of the CNS occurs very early—often within the first few weeks of the primary infection. This initial invasion is typically followed by a prolonged asymptomatic period that can last for years to decades before severe neurological deficits manifest.

**Clinical Manifestations**
The clinical spectrum of neurosyphilis is broadly categorized into four major syndromes:

| Syndrome | Pathophysiology & Clinical Features |
| :--- | :--- |
| **Meningeal syphilis** | Presents as acute meningitis or aseptic meningitis. Patients exhibit typical meningeal irritation signs like headache, stiff neck, and photophobia. |
| **Meningovascular syphilis** | Characterized by [[vasculitis]] of the cerebral arteries. The resulting ischemia can lead to acute neurological deficits, including embolic stroke or cerebral [[infarction]]. |
| **General paresis of insane** | A progressive form of [[Acute Bacterial Meningitis\|meningoencephalitis]] leading to widespread cerebral degeneration. Manifests as severe personality changes, memory loss, hallucinations, impaired judgment, and [[Vascular Dementia\|dementia]]. |
| **[[Tabes dorsalis]]** | Caused by the severe demyelination of the posterior columns and dorsal roots of the spinal cord. Presents with sensory ataxia, loss of proprioception, characteristic "lightning pains," and absent deep tendon reflexes. |

**Mnemonic** to remember the four classic presentations of Neurosyphilis:
**M**ad **M**en **G**et **T**witchy
*   **M**eningeal syphilis
*   **M**eningovascular syphilis
*   **G**eneral paresis of insane
*   **T**abes dorsalis

> [!warning] Diagram Alert
> cross-section of the spinal cord highlighting the selective demyelination of the posterior columns seen in tabes dorsalis

**Laboratory Diagnosis**
Diagnosis relies heavily on correlating clinical findings with [[Cerebrospinal fluid]] (CSF) analysis and targeted serology.

*   **Cerebrospinal fluid (CSF) Examination**:
    *   **VDRL-CSF test**: The Venereal Disease Research Laboratory test performed directly on CSF is highly specific and is considered much more reliable for diagnosing neurosyphilis than testing serum VDRL.
    *   **Biochemical/Cytological Changes**: CSF analysis typically reveals an elevated protein concentration, lymphocytic pleocytosis (an increase in the number of [[lymphocytes]]), and occasionally a decreased glucose concentration.
*   **Molecular Diagnosis**:
    *   **[[Recombinant DNA technology and polymerase chain reaction|Polymerase Chain Reaction]] (PCR)**: PCR amplification targeting ***Treponema pallidum*** specific genes is of paramount importance. It is highly sensitive and allows for the definitive diagnosis of both [[congenital syphilis]] and neurosyphilis.
*   **Treponemal Tests** (e.g., FTA-ABS test, TPHA test): Performed to confirm the presence of specific treponemal antibodies, effectively ruling out biological false-positive reactions commonly seen in non-treponemal screening tests.

**Treatment and Management**
*   **Drug of Choice**: **[[Antibacterials that Inhibit Cell Wall Synthesis\|Penicillin G]]** (or [[Ampicillin]]). These beta-lactam antibiotics are administered in large intravenous doses because they can effectively cross the inflamed Blood-Brain Barrier to reach therapeutic concentrations within the CNS.
*   **Alternatives**: For patients with a severe penicillin allergy, alternative regimens like [[Antibacterials that Inhibit Cell Wall Synthesis|Ceftriaxone]] or [[Chloramphenicol]] (which offers excellent penetration into the CSF) may be used depending on clinical susceptibility testing.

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
