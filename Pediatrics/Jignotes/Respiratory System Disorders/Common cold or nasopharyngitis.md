---
status: pending
tags: []
subject: Pediatrics
topic: Respiratory System Disorders
up: 318
---

# Common cold or nasopharyngitis

### **Common Cold (Nasopharyngitis)**

Nasopharyngitis, commonly known as the common cold, is the most frequent medical problem encountered in childhood, especially in primary care settings. Children typically experience an average of six to ten episodes of this infection annually as they acquire immunity to various environmental viruses. 

#### **Etiology and Pathogenesis**
*   **Primary Pathogens**: The illness is predominantly viral in origin. The most frequently implicated agents are rhinovirus, adenoviruses, [[influenza virus]], [[parainfluenza virus]], and [[respiratory syncytial virus]].
*   **Bacterial Pathogens**: Occasionally, bacteria such as *Streptococcus pneumoniae* and *[[Haemophilus influenzae]]* may be involved, usually as secondary invaders.
*   **Transmission**: Infections are highly contagious and are primarily spread via droplet infection from infected individuals. 
*   **Pathology**: Viral invasion leads to mucosal shedding of epithelial and inflammatory cells, resulting in secretions that may eventually turn purulent (which does not inherently indicate a bacterial superinfection). 

#### **Clinical Features**
The clinical presentation is typically self-limiting, generally lasting for 3 days, although symptoms can persist for up to 2 weeks.
*   **Nasal Symptoms**: Patients present with a thin, clear rhinorrhea (nasal discharge) that may later become thick and purulent. 
*   **Respiratory Distress in Infants**: Nasopharyngeal congestion leads to significant nasal obstruction. This is particularly problematic and pronounced in young babies because they are obligate nose breathers, frequently leading to feeding difficulties and marked irritability.
*   **Systemic Symptoms**: Low-to-moderate grade fever, lethargy, malaise, and refusal to feed.
*   **Throat and Cough**: Examination often reveals an inflamed throat. The narrowing of the airway and pharyngeal irritation trigger a dry, hacking cough. 
*   **Associated Regional Signs**: 
    *   **Ears**: The [[Eustachian tube]] opening may become blocked by inflammation, leading to a congested [[tympanic membrane]] and [[serous otitis media]].
    *   **Eyes**: Excessive lacrimation can occur due to the blockage of the nasolacrimal ducts within the nasal cavity.
    *   **Lymph nodes**: Cervical lymphadenopathy is frequently present.

> [!warning] Diagram Alert
> Flowchart mapping the anatomical spread of viral nasopharyngitis to regional structures causing specific complications (e.g., Eustachian tube -> Otitis Media; Nasolacrimal duct -> Epiphora; Lower Airway -> Bronchiolitis)

#### **Complications**
Viral nasopharyngitis can progress or predispose the child to secondary infections and exacerbations of underlying reactive airway diseases. 

**Mnemonic to remember Common Cold Complications:** **B-A-B-L-O-S**
*   **B**ronchopneumonia
*   **A**sthma exacerbation
*   **B**ronchiolitis
*   **L**aryngitis
*   **O**titis media
*   **S**inusitis

#### **Differential Diagnosis**
It is critical to distinguish a simple viral cold from other causes of chronic or atypical rhinitis and nasal discharge:
*   **Foreign Body Aspiration/Insertion**: Should be strongly suspected if there is *unilateral* serosanguineous (blood-tinged) or purulent nasal discharge.
*   **[[Allergic Rhinitis]]**: Presents with clear mucoid discharge and sneezing, usually without a history of infectious contacts but with a personal or family history of allergy.
*   **Drug-induced Rhinitis**: Intermittent use of [[rifampicin]] may cause a flu-like syndrome. Drugs like reserpine and [[prochlorperazine]] can cause isolated nasal stuffiness.
*   **[[Congenital Syphilis]] (Snuffles)**: Presents as severe rhinitis with bilateral serosanguineous discharge in the first few weeks of life, often excoriating the upper lip and leaving fine scars (rhagades). 

#### **Management and Treatment**
The management of nasopharyngitis is almost entirely supportive, focusing on symptom relief and maintaining hydration.

*   **Fever and Pain Relief**: [[Paracetamol]] (acetaminophen) is the drug of choice for relieving discomfort, irritability, and fever.
*   **Nasal Clearance**: Saline nose drops are highly effective and recommended for clearing nasal passages, especially before feeding in infants. Proprietary decongestant nose drops and oral decongestants are generally ineffective in young children and are best avoided.
*   **Cough Management**: **Do not give cough syrups.** Suppressing the cough reflex in infants and young children can lead to the retention of mucoid secretions in the bronchi, predisposing the child to spasmodic cough, wheezing, [[atelectasis]], and secondary bacterial infections. 
*   **Role of Antibiotics**: Antibiotics are of little to no value in uncomplicated viral URTIs and should be strictly avoided unless there are signs of a secondary bacterial infection (e.g., persistent purulent secretions, recurrent fever, or development of bronchopneumonia). 
*   **Supplements**: There is no conclusive medical evidence supporting the use of high-dose [[Vitamin C]] or [[Zinc]] for the treatment of the common cold in children.
*   **Nursing and Home Care**: The child should be kept warm and protected from sudden cold exposure. Continued regular feeding and increased fluid intake are essential to maintain adequate hydration.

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
