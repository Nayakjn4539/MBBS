---
status: pending
tags: []
subject: Pediatrics
topic: Newborn Care
up: 147
---

# Cleft Lip and Cleft palate in neonate

### Definition and Incidence
Cleft lip and cleft palate are among the most common congenital craniofacial deformities seen in the neonatal period. 
*   **Incidence:** Affects approximately 1 in 700 to 1 in 1000 live births. The incidence is higher in Asian populations.
*   **Laterality:** Isolated unilateral clefts occur twice as frequently on the left side compared to the right side. 
*   **Presentation Distribution:** Combined cleft lip and palate is the most common presentation (50%), followed by isolated cleft palate (30%), and isolated cleft lip or cleft lip and alveolus (20%). Bilateral clefts occur in about 10% of cases.

### Embryology and Pathogenesis
The structural defect arises due to insufficient mesenchymal migration and the incomplete fusion of the developing maxillary processes and nasal processes during the 4th through 7th week of intrauterine life. When the tissues that form the upper lip fail to join up in the midline of the face, a gap or cleft occurs.

### Etiology and Risk Factors
The exact etiology is multifactorial, involving a combination of genetic and environmental influences.
*   **Genetic Factors:** Inherited gene defects from one or both parents.
*   **Environmental/Teratogenic Exposure:** Maternal exposure during early pregnancy to teratogenic agents such as anticonvulsant drugs ([[phenytoin]], [[sodium valproate]]), alcohol consumption, and [[cocaine]].
*   **Syndromic Associations:** Frequently associated with various genetic syndromes including Van der Woude syndrome, [[Down syndrome]], Treacher Collins syndrome, and Goldenhar syndrome. 

### Important Syndromic Associations in Neonates
Thorough clinical examination is necessary to exclude associated [[congenital anomalies]] that might suggest an underlying syndrome.
*   **Pierre Robin syndrome (Pierre Robin Sequence):** Characterized by the triad of cleft palate, an underdeveloped small jaw ([[micrognathia]]), and downward displacement of the tongue (glossoptosis). The prolapse of the tongue into the cleft palate can cause severe airway obstruction.
*   **Di George syndrome:** Associated with a microdeletion at chromosome 22q11. Commonly presents with a combination of cleft palate, [[congenital heart disease]], and thymic hypoplasia. All children with clefts must be evaluated for cardiac anomalies.
*   **CHARGE syndrome:** Cleft lip/palate can be a component of this severe developmental defect.

### Classification
The Veau-Wardill classification is a widely accepted system used to categorize the extent of the clefts.

| Class | Description |
| :--- | :--- |
| **Group I** | Clefts involving the soft palate alone |
| **Group II** | Clefts involving both the soft palate and hard palate |
| **Group III** | Complete unilateral clefts involving the lip and palate |
| **Group IV** | Complete bilateral clefts involving the lip and palate |

> [!warning] Diagram Alert
> Illustration showing the four types of cleft lip and palate based on the Veau-Wardill classification

### Clinical Examination
*   **Visual Inspection:** A cleft lip is usually obvious at birth. However, a full visual examination of the palate, including the uvula, is strictly required.
*   **Hidden Defects:** A submucous cleft of the soft palate cannot be felt on manual palpation alone; it may only present with a bifid uvula.
*   **Systemic Review:** Look for signs of other systemic abnormalities, especially congenital heart defects and limb malformations.

### Complications
Neonates with cleft lip and palate face several immediate and long-term challenges depending on the degree and location of the defect. 

**Mnemonic to remember complications: FEEDS**
*   **F**eeding problems
*   **E**ar infections & Hearing loss
*   **E**sthetics & Airway
*   **D**ental issues
*   **S**peech pathology

*   **Feeding Difficulties:** Inability to form a proper seal causes poor suckling, nasal regurgitation of milk, and an increased risk of [[aspiration pneumonia]].
*   **Ear Infections and Hearing Loss:** Cleft palate alters the musculature around the [[eustachian tube]], causing dysfunction. This leads to recurrent [[otitis media]] and secondary [[conductive hearing loss]] or [[sensorineural hearing loss]].
*   **Airway and Breathing:** Especially concerning when associated with micrognathia (as in Pierre Robin sequence), making breathing difficult.
*   **Speech Problems:** Abnormal nasal airflow leads to velopharyngeal incompetence, resulting in hypernasal speech and impaired articulation.
*   **Dental and Orthodontic Problems:** Alveolar defects can displace, rotate, or prevent the eruption of permanent teeth, resulting in abnormal jaw relationships.

### Management and Timing of Surgery
The management of a neonate with a cleft defect requires a highly coordinated multidisciplinary team approach involving a pediatrician, plastic surgeon, speech and language therapist, dietician, audiologist, ENT consultant, and orthodontist.

#### 1. Immediate Neonatal Management (Feeding and Airway)
*   **Feeding Support:** Early feeding advice is critical. Mothers are advised to use special feeding devices (like squeezable bottles or paladai) and to feed the infant in an upright position to minimize nasal regurgitation and aspiration.
*   **Airway Maintenance:** In syndromic cases with glossoptosis, prone positioning or surgical intervention may be required to maintain a patent airway.

#### 2. Surgical Repair Timeline
*   **Cleft Lip Repair (Cheiloplasty):** Usually performed early, between birth and 3 months of age. The most commonly used technique is the Millard technique (rotation-advancement technique), which preserves the Cupid's bow and improves nasal tip symmetry.
*   **Cleft Palate Repair (Palatoplasty):** Repair is generally deferred until the baby is several months old, typically performed between 6 to 12 months of age. Delaying the repair slightly allows for growth, as excessively early repair may impair the development of the mid-face. Common techniques include Von Langenbeck procedure, Veau procedure, and Kilner-Wardill procedure.
*   **Secondary Surgeries:** Follow-up interventions like bone grafting, pharyngoplasty (for velopharyngeal incompetence), and orthodontic realignment are carried out between age 2 and late teen years.

#### 3. Postoperative Care and Follow-up
*   Immediate postoperative care focuses on pain control, wound care, and feeding adaptations.
*   Mandatory hearing tests at birth with regular audiological follow-up to detect and treat deafness early.
*   [[Speech therapy]] is initiated from 15 months of age to assist in language development and assess communication skills.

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
