---
status: pending
tags: []
subject: Dermatology
topic: Sweat Gland Disorders
up: 197
---

# Hyperhidrosis

### **Definition and Pathophysiology**
Hyperhidrosis is a condition characterized by excessive sweating beyond what is physiologically necessary for normal thermoregulation. The primary structures involved are the [[Sweat#Eccrine Sweat Glands|eccrine sweat glands]], which are sympathetically innervated but use [[acetylcholine]] as their primary neurotransmitter. 

### **Classification and Etiology**
Hyperhidrosis can be broadly divided into generalized, localized, and gustatory forms. 

#### **1. Generalized Hyperhidrosis**
Affects the entire body surface and is often secondary to an underlying systemic disease, medication, or physiological state.

*Mnemonic to remember causes of Generalized Hyperhidrosis:* **SWEAT**
*   **S**ystemic / Spinal: Febrile illnesses, [[concussion]], [[Parkinson's disease]], spinal cord transection.
*   **W**omen's changes: Pregnancy, [[menopause]].
*   **E**ndocrine: [[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]], [[Acromegaly]], [[diabetes mellitus]], [[General Medicine/Jignotes/Endocrine/Pheochromocytoma]], [[Hypoglycemia in neonate|hypoglycemia]].
*   **A**gents / Drugs: Anticholinesterases, [[selective serotonin reuptake inhibitors]] (SSRIs), Antidepressant Drugs (Antidepressant Drugs), antiglaucoma agents, bladder stimulants, opioids, sialogogues, salicylism, substance abuse.
*   **T**umors: [[Lymphoma]], [[Neuroendocrine Neoplasms#Carcinoid Syndrome|carcinoid syndrome]].

#### **2. Localized Hyperhidrosis**
Affects specific anatomic regions, most commonly the palms, soles, axillae, or forehead. It is often idiopathic or triggered by emotional stimuli (fear, anxiety). Less commonly, localized sweating occurs over specific cutaneous lesions or syndromes:
*   Blue rubber bleb nevus syndrome
*   [[Glomus tumors]]
*   Sudoriferous hemangioma
*   POEMS syndrome
*   Gopalan syndrome (burning feet syndrome)
*   Complex regional pain syndrome
*   Pachydermoperiostosis

#### **3. Gustatory Hyperhidrosis**
Excessive sweating on the forehead, scalp, upper lip, perioral region, or sternum occurring shortly after eating specific foods (e.g., spicy foods, tomato sauce, chocolate, coffee, hot soups).
*   **Idiopathic**
*   **Frey syndrome** (auriculotemporal syndrome): Occurs post-operatively or after injury to the parotid gland.
*   **Hyperactivity of sympathetic nerves**: e.g., Pancoast tumor.
*   **Sensory neuropathy**: Secondary to diabetes mellitus or [[HSV Infection|herpes zoster]].

---

### **Clinical Evaluation and Diagnostic Mapping**
Diagnosis is primarily clinical, focusing on history to differentiate primary focal hyperhidrosis from secondary systemic causes. When planning procedural or surgical treatment, mapping the hyperhidrotic area is essential.

*   **Minor's starch-iodine test**: An iodine solution is applied to the skin and allowed to dry, followed by a dusting of starch powder. When sweat is produced, it mixes with the iodine and starch, creating a dark blue or black color.
*   **Cobalt chloride test**: Another option used for sweat mapping prior to focal treatments.

> [!warning] Diagram Alert
> Flowchart demonstrating the step-by-step procedure of Minor's starch-iodine test and the expected color change mapping out the exact anatomic location of active eccrine sweat glands

---

### **Management and Treatment Options**

| Treatment Modality | Specific Agents / Procedures | Clinical Notes & Side Effects |
| :--- | :--- | :--- |
| **Topical Agents** | Aluminum chloride (10–35% solution) | First-line therapy. Apply nightly to a completely dry axilla (use a hair dryer to prevent irritation) and wash off after 6–8 hours. Concentration for palms/soles can be up to 50% with/without occlusion. |
| | Topical glycopyrrolate | May help alleviate compensatory hyperhidrosis after surgery. |
| **Systemic Medications** | Glycopyrrolate, oxybutynin, propantheline bromide, benztropine | Systemic anticholinergics are effective but limited by significant adverse effects (e.g., dry mouth, blurred vision, constipation, urinary retention). |
| | Clonidine, diltiazem | Used off-label to reduce localized hyperhidrosis. |
| **Procedural Interventions** | Iontophoresis | Highly effective for palmoplantar hyperhidrosis. Can be enhanced by adding glycopyrronium bromide to the water bath. |
| | **Botulinum toxin A** | Injected directly into the dermis (e.g., 50 units/axilla; 100-150 units/palm). Blocks acetylcholine release. Lasts 4–12 months. *Note: Palmar injections are very painful (require wrist nerve block) and may cause temporary loss of fine motor hand movements.* |
| | **Botulinum toxin B** (Myobloc) | Also effective, but generally has a shorter duration of response compared to Type A. |
| | Microwave technology, Nd:YAG laser | Newer, non-surgical modalities for targeted destruction of sweat glands. |
| **Surgical Interventions** | Axillary excision, Subcutaneous curettage, [[Liposuction]] | Removes actively sweating axillary skin and underlying glands. Requires accurate pre-operative mapping (e.g., Minor's starch-iodine test). |
| | **Upper thoracic sympathectomy** | Reserved for severe, refractory [[Botulinum Toxin#Palmar Hyperhidrosis\|palmar hyperhidrosis]]. Involves endoscopic electrocautery or clipping of the 3rd to 5th rib sympathetic levels. <br><br>**Major Risks:** Compensatory hyperhidrosis (frequently severe and permanent), gustatory hyperhidrosis, [[Horner's Syndrome\|Horner syndrome]], [[pneumothorax]]. |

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
