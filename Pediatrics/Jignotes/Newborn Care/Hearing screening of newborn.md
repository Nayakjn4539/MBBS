---
status: pending
tags: []
subject: Pediatrics
topic: Newborn Care
up: 156
---

# Hearing screening of newborn

### Significance and Rationale for Screening
The development of normal speech, language, and cognitive skills relies heavily on intact hearing. Impaired hearing is strongly associated with severe impairments in language and communication. 
*   **Prevalence:** Significant [[hearing loss]] is present in 1 to 3 per 1000 newborns. 
*   **Unreliable Methods:** Traditional "home tests" (such as clapping hands behind the baby) are highly unreliable and should never replace formal objective hearing assessments. Therefore, objective instrumental screening is mandatory for early detection.

### The "1-3-6" Rule of Newborn Hearing Screening
An internationally recognized benchmark for infant hearing screening and intervention programs is the **1-3-6 rule**, which ensures timely management to match physical and social development:
1.  **By 1 month of age:** Complete primary screening of all newborns for hearing loss.
2.  **By 3 months of age:** Complete secondary definitive diagnostic testing for infants who fail the initial screening.
3.  **By 6 months of age:** Ensure early intervention (e.g., hearing aids, cochlear implant) is initiated for those diagnosed with hearing impairment.

> [!warning] Diagram Alert
> flowchart depicting the 1-3-6 rule algorithm for newborn hearing screening starting from birth to intervention at 6 months

### Target Population: Universal vs. High-Risk Screening
*   **Universal Screening:** Ideally, all neonates must be screened for hearing within 24–48 hours after birth. Universal screening utilizes otoacoustic emissions or automated brainstem audiometry. 
*   **High-Risk Screening:** In resource-limited settings where universal screening might not be immediately feasible, screening is stringently targeted towards high-risk neonates. Previous targeted screening alone missed 50% of cases, highlighting the superiority of universal programs. 

**Mnemonic for High-Risk Neonates:** Think **"HEAR ME"** to remember the major indications for high-risk targeted screening:
*   **H** - [[Hereditary Hyperbillirubinemia|Hyperbilirubinemia]] (severe enough to require [[Neonatal Jaundice#Exchange Transfusion|exchange transfusion]]).
*   **E** - **E**ar and craniofacial anomalies (e.g., cleft palate).
*   **A** - [[Asphyxia]] (perinatal hypoxia) and **A**minoglycoside antibiotic toxicity.
*   **R** - Rubella and other congenital [[Congenital Malformations of Newborn#TORCH Infections|TORCH infections]] (especially [[cytomegalovirus]]).
*   **M** - [[Acute Bacterial Meningitis|Meningitis]] (bacterial, strongly associated with post-infectious deafness).
*   **E** - **E**xtended NICU admission (stay > 48 hours) or Neurodegenerative disorders / [[Down Syndrome|Down's syndrome]].

### Modalities for Hearing Assessment

A two-step screening process (often OAE followed by AABR for referrals) is widely utilized to confirm sensorineural hearing impairment.

| Test Modality | Principle and Utility | Age / Target |
| :--- | :--- | :--- |
| **Otoacoustic emission (OAE)** | Evaluates cochlear pathway function. It is easy, quick, and acts as an excellent first-line screening test. *Note: Can be affected by ear canal obstruction or middle ear effusion.* | Any age; primary neonatal screening |
| **Automated auditory brainstem response (AABR)** | Measures the integrity of the [[cochlea]], auditory nerve, and brainstem. | Any age; primary neonatal screening or follow-up for OAE failures |
| **Brainstem evoked response audiometry (BERA)** | Takes about 30 minutes. Acts as a highly reliable confirmatory diagnostic test for babies who fail the initial screens. | Any age; definitive diagnostic test |
| **Auditory steady-state response (ASSR)** | Takes about 1 hour. It is crucial for determining specific thresholds to decide between prescribing a hearing aid versus a cochlear implant. | Confirmatory and therapeutic planning stage |
| **Impedance audiometry (IA)** | Specifically used to evaluate for [[conductive deafness]] (e.g., middle ear issues). Takes about 10 minutes. | Differentiating conductive vs. sensorineural loss |

### Management and Intervention
If a newborn fails the screening and is diagnosed with a permanent [[sensorineural hearing loss]] after confirmatory tests like BERA, timely intervention is critical:
*   **Hearing Aids:** First-line therapy for mild to moderate hearing loss. Bilateral rehabilitation is preferred for better sound localization and speech understanding.
*   **Cochlear Implant:** Indicated for bilateral profound sensorineural hearing loss that is not mitigated by hearing aids. With modern advancements, this procedure can be performed in children less than 2 years of age. *Important:* Children must receive specific immunizations (pneumococcal, meningococcal, and Haemophilus influenzae type B) at least 1 month prior to cochlear implantation.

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
