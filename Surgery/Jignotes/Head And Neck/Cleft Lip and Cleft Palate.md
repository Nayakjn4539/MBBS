---
status: pending
tags: []
subject: Surgery
topic: Head And Neck
up: 94
---
# Cleft Lip and Cleft Palate

### Introduction
Cleft lip and cleft palate are among the most common congenital anomalies of the head and neck. They represent a failure of fusion of embryological processes during facial development. These conditions are multifactorial, involving genetic and environmental factors (e.g., maternal smoking, alcohol, drugs like phenytoin/steroids).

---

### Embryology and Pathogenesis

*   **Developmental Timeline:** The face develops between the 4th and 8th weeks of intrauterine life.
*   **Cleft Lip:** Results from the failure of fusion between the maxillary process and the medial nasal process (frontonasal process).
*   **Cleft Palate:** Results from the failure of fusion of the two palatine processes of the maxilla with each other and with the premaxilla (primary palate).
    *   **Type I:** Complete failure of fusion between premaxilla and both palatine processes.
    *   **Type II:** Incomplete fusion, ranging from bifid uvula to bifid soft palate.

> [!warning] Diagram Alert
> Embryological development of the face showing the fusion of maxillary and medial nasal processes

---

### Classification

There are various classification systems, but the **LAHS Classification** is clinically very useful for documentation.

#### LAHS Classification (Kreins)
This system uses an acronym to describe the anatomical involvement.
*   **L:** Lip
*   **A:** Alveolus
*   **H:** Hard Palate
*   **S:** Soft Palate

**Notation Rules:**
*   **Capital letters (LAHS):** Complete cleft.
*   **Small letters (lahs):** Incomplete cleft.
*   **Asterisks (*):** Microclefts.
*   **LAHSHAL:** Indicates a bilateral cleft (Right side - Central - Left side).

#### Descriptive Classification
1.  **Unilateral Cleft Lip:** Can be incomplete or complete.
2.  **Bilateral Cleft Lip:** Involves both sides of the lip.
3.  **Cleft Palate:** Can be isolated or associated with cleft lip.
    *   **Submucous Cleft Palate:** Mucosa is intact, but the underlying muscle is cleft. Often presents with a bifid uvula.

---

### Clinical Features and Complications

Patients present with obvious structural defects at birth, but the implications extend beyond cosmesis.

#### 1. Feeding Difficulties
*   Inability to create a vacuum required for sucking (especially in cleft palate).
*   Nasal regurgitation of milk.
*   [[Failure to thrive]] if nutrition is not managed.

#### 2. Airway Issues
*   Potential obstruction, particularly in [[Cleft Lip and Cleft Palate#Pierre Robin Sequence|Pierre Robin Sequence]] (see below).

#### 3. Ear Infections and Hearing Loss
*   Dysfunction of the [[Eustachian tube]] (specifically the tensor veli palatini muscle).
*   Leads to recurrent [[serous otitis media]] and conductive [[Sensorineural Deafness|deafness]].

#### 4. Speech Abnormalities
*   **Hypernasality:** Due to velopharyngeal insufficiency (inability to separate the oral and nasal cavities).
*   Articulation disorders.

#### 5. Dental and Skeletal Problems
*   Hypoplastic/small [[maxilla]].
*   Crowded or missing teeth (especially the lateral incisors in the cleft line).
*   Malocclusion (Class III skeletal relationship).

#### 6. Cosmetic Deformity
*   Facial asymmetry and scarring.

---

### Associated Syndromes

Clefts may be isolated or part of a syndrome.

#### Pierre Robin Sequence
A triad of anomalies:
1.  **Micrognathia:** Small [[mandible]].
2.  **Glossoptosis:** Posterior displacement of the [[tongue]], leading to airway obstruction.
3.  **Cleft Palate:** Usually U-shaped.

---

### Management

Management is multidisciplinary, involving surgeons (plastic/maxillofacial), orthodontists, speech therapists, ENT specialists, and clinical nurse specialists.

#### Pre-surgical Management
*   **Counseling:** Reassurance for parents regarding prognosis and feeding.
*   **Feeding Support:** Use of special teats/bottles (e.g., haberman feeder), spoons, or palatal obturators to assist nutrition.
*   **Airway:** Nursing in prone position for Pierre Robin sequence to prevent tongue fall-back; rarely requires [[tracheostomy]] or tongue-lip adhesion.

#### Surgical Management

**1. Timing of Surgery**
*   **Cleft Lip Repair:** Generally performed around **3 months** of age.
    *   **Mnemonic: Rule of 10s** (Guidelines for safe general anesthesia)
        *   Weight: **10** pounds (approx 4.5 kg)
        *   Hemoglobin: **10** g/dL
        *   Age: **10** weeks
        *   WBC count: < **10**,000/mm³
*   **Cleft Palate Repair:** Generally performed between **6 to 18 months**.
    *   Ideally before the development of speech to prevent compensatory articulation errors.

**2. Surgical Techniques**

| Procedure | Purpose | Common Techniques |
| :--- | :--- | :--- |
| **Cheiloplasty** | Repair of Cleft Lip | • **Millard’s Rotation-Advancement:** Most common for unilateral.<br>• **Tennison-Randall:** Triangular flap technique.<br>• **Manchester repair:** For bilateral clefts. |
| **Palatoplasty** | Repair of Cleft Palate | • **Von Langenbeck:** Bipedicle mucoperiosteal flaps.<br>• **Veau-Wardill-Kilner:** V-Y pushback (lengthens the palate).<br>• **Furlow’s Z-plasty:** Double opposing Z-plasty to reconstruct the muscle sling. |
| **Alveolar Bone Grafting** | Repair of Alveolus | Usually done at **9–11 years** (mixed dentition stage) using cancellous bone (e.g., from iliac crest) to support permanent canine eruption. |

> [!warning] Diagram Alert
> Sketch of Millard’s rotation-advancement technique showing incision lines on the lip

#### Post-operative and Long-term Care
*   **Speech Therapy:** Essential for correcting articulation errors.
*   **ENT Surveillance:** Regular audiometry and management of [[otitis media]] (may require grommets/ventilation tubes).
*   **Orthodontics:** Alignment of teeth and maxillary expansion.
*   **Secondary Revisions:** Lip revision or rhinoplasty (nose correction) usually done after facial growth is complete (adolescence).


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
