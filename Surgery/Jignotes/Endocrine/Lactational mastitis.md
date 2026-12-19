---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 192
---
# Lactational (Puerperal) Mastitis

### Definition
Lactational mastitis is an acute inflammatory condition of the breast tissue (cellulitis) that occurs during the period of [[Physiology of Lactation|lactation]], typically within the first 6 weeks of breastfeeding. It arises due to the entry of bacteria into the breast tissue, often superimposed on milk stasis.

### Aetiology and Pathogenesis
The primary cause is bacterial invasion combined with milk stasis.

*   **Causative Organism:** [[Staphylococcus aureus]] is the most common pathogen. Occasionally, Streptococci may be involved.
*   **Mode of Infection:**
    *   Bacteria from the infant's [[oropharynx]] enter the breast tissue through a cracked nipple or abrasion during suckling.
    *   Can occasionally be of haematogenous origin (rare).
*   **Predisposing Factors:**
    *   **Milk Stasis:** Blocked lactiferous duct or engorgement provides a rich culture medium for bacteria.
    *   **Nipple Trauma:** Fissures, cracks, or sores on the nipple.
    *   **Poor Hygiene:** Inadequate cleaning of the nipple area.

> [!warning] Diagram Alert
> Drawing showing the cross-section of a lactating breast with a cracked nipple acting as a portal of entry for bacteria, leading to segmental inflammation

### Types of Intramammary Infection
Infection can localize in different planes of the breast:
1.  **Subareolar mastitis:** Infection of the glands of Montgomery or a furuncle under the areola.
2.  **Intramammary mastitis:** Infection within the breast parenchyma (most common presentation of lactational mastitis).
3.  **Retromammary mastitis:** Infection in the loose areolar tissue behind the breast (often due to spread from rib/chest wall pathology like tuberculosis, but can be an extension of deep breast abscess).

### Clinical Features
The patient is usually a lactating mother presenting with acute onset of symptoms.

*   **Symptoms:**
    *   **Pain:** Severe, throbbing pain in the breast.
    *   **Systemic Symptoms:** High-grade [[fever]] with chills and rigors, malaise.
    *   **Swelling:** Diffuse or localized heaviness.
*   **Signs:**
    *   **Inspection:** The skin over the affected segment is red (erythematous), warm, and oedematous.
    *   **Palpation:**
        *   **Tenderness:** Exquisite tenderness over the inflamed area.
        *   **Induration:** Diffuse brawny induration (hardening) of the breast tissue.
        *   **Discharge:** Purulent discharge may be expressed from the nipple.
        *   **Lymphadenopathy:** Tender, enlarged axillary lymph nodes may be present.

### Differential Diagnosis

| Feature | Lactational Mastitis | [[Invasive Carcinoma of Breast#Inflammatory Carcinoma\|Inflammatory Carcinoma]] of Breast | [[Breast feeding problems#Breast Engorgement\|Breast Engorgement]] |
| :--- | :--- | :--- | :--- |
| **Onset** | Acute, usually early lactation | Insidious to rapid | Early postpartum (bilateral) |
| **Systemic Signs** | High fever, chills | Usually absent/low grade | Mild fever possible |
| **Pain** | Severe, localized | Heaviness, discomfort | Generalized discomfort |
| **Skin Appearance** | Segmental redness | **Peau d'orange**, diffuse brawny oedema, erythema | Tense, shiny |
| **Palpation** | Tender induration | "Stony hard" mass may not be discrete | Firm, tender, bilateral |
| **Response to Rx** | Responds to antibiotics | No response to antibiotics | Responds to milk expression |

### Management

The goal is to treat the infection and prevent the progression to a breast abscess.

#### 1. General Measures
*   **Breast Support:** Use a firm bra to support the heavy, inflamed breast and relieve pain.
*   **Analgesia:** NSAIDs or [[paracetamol]] to control pain and fever.
*   **Hydration:** Ensure adequate fluid intake.

#### 2. Breastfeeding and Milk Removal
**Do not stop breastfeeding.** Stasis worsens the infection.
*   Empty the breast regularly.
*   If the breast is too painful to suckle, or the nipple is deeply cracked, **express the milk** manually or use a breast pump.
*   **Rational:** Stagnant milk acts as a culture medium; emptying it reduces bacterial load and pain.

#### 3. Antibiotic Therapy
*   Start **broad-spectrum antibiotics** immediately.
*   **Drug of Choice:** Flucloxacillin or Co-amoxiclav (Augmentin) are commonly used to cover penicillinase-producing *S. aureus*.
*   Erythromycin or Cephalosporins can be used in penicillin-allergic patients.

### Complications

If treated inadequately or late, mastitis can progress to serious complications.

#### 1. Breast Abscess
*   **Pathophysiology:** Formation of localized pus collection due to tissue necrosis.
*   **Diagnosis:**
    *   Suspect if fever persists despite 48 hours of antibiotics.
    *   Presence of **brawny induration** (do *not* wait for fluctuation to appear in the breast, as it is a late sign).
    *   **Ultrasound** is the gold standard to confirm a collection.
*   **Treatment:**
    *   **Aspiration:** Ultrasound-guided needle aspiration (can be repeated).
    *   **Incision and Drainage (I&D):** If aspiration fails or skin is threatened.

#### 2. Antibioma
*   **Definition:** A sterile, thick-walled abscess cavity filled with sterile pus flaques, surrounded by fibrous tissue.
*   **Cause:** Improper use of antibiotics without draining the pus.
*   **Presentation:** A large, hard, mobile, non-tender lump that mimics a carcinoma.
*   **Diagnosis:** FNAC (Fine Needle Aspiration Cytology) is essential to differentiate from cancer.
*   **Treatment:** Excision.

#### 3. Milk Fistula
*   Can occur following spontaneous rupture or surgical drainage of an abscess if a major lactiferous duct is damaged.
*   Presents as persistent leakage of milk from a non-healing wound.

### Mnemonic for Management
**"S.H.A.P.E."**
*   **S**upport the breast
*   **H**eat (Warm compresses before feeding to aid flow, cool after)
*   **A**ntibiotics (Anti-staphylococcal)
*   **P**ain relief (Analgesics)
*   **E**mpty the breast (Keep breastfeeding or express)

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
