---
status: pending
tags: []
subject: Surgery
topic: Head And Neck
up: 96
---

# Ear Surgeries

### Surgical Management of the External Ear

#### 1. Pinna Haematoma Drainage
Trauma to the pinna (auricle) can cause bleeding between the perichondrium and the cartilage. If left untreated, the cartilage is deprived of its blood supply and undergoes necrosis, resulting in a deformity known as cauliflower ear.

*   **Pathology:** Separation of the perichondrium from the underlying cartilage by a haematoma.
*   **Procedure:**
    *   **Incision:** A generous incision is made under anaesthesia to evacuate the clot.
    *   **Securement:** A pressure dressing or compressive sutures (often using buttons or bolsters) are applied to re-oppose the perichondrium to the cartilage.
    *   **Medication:** Antibiotic cover is mandatory to prevent perichondritis.

> [!warning] Diagram Alert
> Cross-section of pinna showing haematoma separating perichondrium from cartilage, followed by incision and button suture compression

#### 2. Removal of Foreign Bodies
Foreign bodies in the external auditory canal are common, particularly in children.

*   **Technique:** Removal is best attempted at the first instance by an experienced practitioner using a microscope.
*   **Anaesthesia:** General anaesthesia may be required in children or patients with learning difficulties to ensure safety and prevent injury to the [[tympanic membrane]].
*   **Special Precaution:** **Button batteries** in the ear are an emergency and must be removed within one hour to prevent chemical corrosion and perforation.

---

### Surgical Management of the Middle Ear

#### 1. Surgery for Otosclerosis
[[Otosclerosis]] is a bone remodeling disorder afecting the otic capsule, leading to fixation of the stapes footplate and conductive [[hearing loss]].

*   **Stapedotomy:** This is the preferred surgical intervention.
    *   A small hole is created in the fixed stapes footplate.
    *   A prosthesis (piston) is placed to reconnect the incus to the inner ear fluids, restoring the transmission of sound vibrations.
*   **Stapedectomy:** Total removal of the stapes footplate (less common now than stapedotomy).

#### 2. Management of Middle Ear Infections
Chronic ear disease, such as [[Otitis Media#Chronic Otitis Media|chronic otitis media]] (COM), may lead to intracranial sepsis if untreated, necessitating surgical clearance.

*   **Tympanoplasty:** Repair of the tympanic membrane (eardrum) and reconstruction of the ossicular chain.
    *   *Note:* The outer layer of the tympanic membrane migrates outwards, aiding the self-cleaning mechanism of the ear canal. Surgery must respect this epithelial migration.
*   **Mastoidectomy:** Removal of infected air cells within the mastoid bone.
    *   Indicated for [[cholesteatoma]] or unsafe chronic otitis media to prevent complications like meningitis or brain abscess.
    *   Pain in the ear (otalgia) can be referred; if the ear looks normal on otoscopy, surgeons must rule out malignancy in the [[larynx]] or hypopharynx before proceeding with ear interventions.

---

### Surgical Management of the Inner Ear and Skull Base

#### 1. Vestibular Schwannoma Excision
Vestibular schwannoma (Acoustic Neuroma) is a benign tumour of the vestibulocochlear nerve (CN VIII).

*   **Diagnosis:**
    *   Often presents with asymmetric [[sensorineural hearing loss]] or [[tinnitus]].
    *   **Imaging:** [[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]] (MRI) is the gold standard for identifying soft tissue abnormalities in the cerebellopontine angle.
    *   [[Computed Tomographyscan|Computed Tomography]] (CT) scans may show occlusion of the internal acoustic meatus.
*   **Surgical Approaches:**
    *   Microsurgical excision is performed to remove the tumour while attempting to preserve facial nerve function.
    *   Approaches include translabyrinthine (sacrifices hearing), retrosigmoid, or middle fossa approaches depending on tumor size and hearing status.

> [!warning] Diagram Alert
> MRI scan of the brain showing a vestibular schwannoma in the cerebellopontine angle extending into the internal auditory meatus

#### 2. Cochlear Implantation
Used for severe to profound sensorineural hearing loss where hearing aids are insufficient. While specific surgical steps are not detailed in the provided text, the condition of congenital sensorineural hearing loss is a primary indication.

---

### Surgical Anatomy and Risk Factors

**The Facial Nerve (CN VII)**
The facial nerve pursues a tortuous course through the temporal bone and [[middle ear]]. It is at risk during all ear surgeries.

| Site of Potential Damage | Etiology / Context |
| :--- | :--- |
| **Cerebellopontine Angle** | Vestibular Schwannoma surgery |
| **Internal Auditory Meatus** | Fracture or surgical dissection |
| **Middle Ear** | Chronic ear disease surgery (Mastoidectomy) |
| **Stylomastoid Foramen** | Skull base surgery |

*   **Bell's Palsy:** Note that 75% of facial palsies are Bell's palsy (viral etiology) and require steroids/eye protection, not immediate surgery, but structural causes must be ruled out via examination and MRI.

---

### Mnemonics for Ear Symptoms

**"O-H-D-T-V"** (The Big 5 Ear Symptoms)
*   **O**talgia (Pain - check for referred pain!)
*   **H**earing loss
*   **D**ischarge (Otorrhoea)
*   **T**innitus
*   **V**ertigo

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
