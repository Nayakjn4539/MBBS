---
status: pending
tags: []
subject: Surgery
topic: Abdomen-Rectum And Anus
up: 396
---

# Ano-rectal Abscess

An anorectal abscess is a collection of pus in the tissue spaces surrounding the anal canal and rectum. It is an acute inflammatory condition arising primarily from the infection of anal glands located in the intersphincteric space.

## Etiology

The majority of anorectal abscesses are **Cryptoglandular** in origin (90%).

*   **Pathogenesis:** Infection begins in the anal crypts (Crypts of Morgagni) at the dentate line $\rightarrow$ spreads to anal glands $\rightarrow$ penetrates the intersphincteric plane $\rightarrow$ spreads to adjacent spaces (perianal, ischiorectal, etc.).
*   **Non-Cryptoglandular causes (10%):**
    *   [[Crohn's disease]].
    *   [[Tuberculosis]].
    *   Trauma/Foreign body.
    *   Malignancy (Carcinoma of anorectum).
    *   Immunosuppression (HIV, Diabetes).
*   **Common Organisms:** *E. coli* (most common), *Staphylococcus aureus*, *Bacteroides*, *Streptococcus*.

**Mnemonic for Non-Cryptoglandular causes:** **KKKK** (Krohn's, Krush/Trauma, Kancer, Koch's/TB).

---

## Surgical Anatomy and Classification

The abscess is classified based on the anatomical space occupied.

| Type | Incidence | Location | Clinical Features |
| :--- | :--- | :--- | :--- |
| **Perianal Abscess** | ~60% (Most Common) | Subcutaneous tissue near the anal verge. | Red, tender, fluctuant swelling at anal verge. Pain aggravated by sitting/defecation. |
| **Ischiorectal Abscess** | ~30% | Ischiorectal fossa (between anal sphincter medially and obturator internus laterally). | Systemic toxicity, high fever, brawny induration. **Fluctuation is a late sign**. |
| **Submucous Abscess** | Less common | Under the mucosa within the anal canal. | Pain and tenderness on Digital Rectal Exam (DRE). Not visible externally. |
| **Pelvirectal Abscess** (Supralevator) | Rare | Above the levator ani muscle. | Severe constitutional symptoms, pelvic tenderness on DRE. No external signs. |
| **Intersphincteric Abscess** | Rare | Between internal and external sphincters. | Deep rectal pain, discharge into anal canal. |

*   **Horseshoe Abscess:** An abscess that spreads from one ischiorectal fossa to the other through the deep post-anal space (behind the anal canal).

> [!warning] Diagram Alert
> Coronal section of the anal canal showing the spaces: Perianal, Ischiorectal, Submucous, and Pelvirectal spaces

---

## Clinical Features

### Symptoms
*   **Pain:** The cardinal symptom. Usually throbbing in nature. Aggravated by defecation, sitting, or coughing.
*   **Swelling:** Perianal lump.
*   **Discharge:** Pus discharge if it ruptures spontaneously.
*   **Systemic features:** Fever with chills and rigors (common in ischiorectal abscess), malaise.

### Signs
*   **Inspection:**
    *   Red, edematous, tender swelling near the anus (Perianal).
    *   Diffused brawny swelling lateral to the anus (Ischiorectal).
*   **Palpation (Digital Rectal Examination - DRE):**
    *   *Note:* DRE may be impossible due to severe pain and spasm.
    *   Tender boggy swelling may be felt.
    *   In supralevator abscess, a tender mass is felt high up in the pelvis.

---

## Differential Diagnosis

1.  **Pilonidal abscess:** Usually in the natal cleft, midline, associated with a sinus and hair.
2.  **Bartholin's cyst abscess:** In females, located in the labia.
3.  **Hydradenitis suppurativa:** Multiple abscesses/sinuses in the skin.
4.  **Infected Sebaceous Cyst.**
5.  **Tuberculosis:** Cold abscess properties.

---

## Investigations

Diagnosis is primarily clinical. Investigations are needed for recurrent, complex cases or to rule out underlying causes.

*   **Blood Tests:** CBC (Leukocytosis), Blood sugar (Diabetes), ESR (TB/Crohn's).
*   **Imaging:**
    *   **Transrectal Ultrasound (TRUS):** To identify deep abscesses and fistula tracks.
    *   **MRI Pelvis:** Gold standard for complex, recurrent, or supralevator abscesses.
    *   **CT Scan:** To check extension into the pelvis.
*   **Examination Under Anesthesia (EUA):** If the patient is in too much pain for clinical assessment.

---

## Management

### Principles
*   **"Pus anywhere must be drained"**.
*   **Do not wait for fluctuation:** In deep abscesses (Ischiorectal), brawny induration and tenderness are indications for drainage. Waiting for fluctuation leads to extension of infection.
*   **Rule:** Abscess should be formed before draining *EXCEPT* in Parotid, Breast, Axillary, Thigh, and **Ischiorectal** abscesses (where early drainage is mandated).

### Surgical Treatment: Incision and Drainage (I&D)
1.  **Anesthesia:** General or Regional (Spinal) anesthesia. Local anesthesia is generally avoided due to acidity of pus and inadequate block.
2.  **Position:** Lithotomy position.
3.  **Incision:**
    *   Cruciate incision or linear incision over the most prominent point (point of maximum tenderness).
    *   **Deroofing:** Skin edges are excised (saucerization) to prevent premature closure of the skin before the deeper cavity heals.
4.  **Procedure:**
    *   Pus is drained and sent for **Culture & Sensitivity**.
    *   Loculi are broken gently with a finger.
    *   Cavity is irrigated with saline and lightly packed with gauze.
    *   A mushroom catheter may be placed for deep pelvic abscesses.

### Medical Management
*   **Antibiotics:** Not a substitute for drainage. Indicated in:
    *   Systemic toxicity/Sepsis.
    *   Cellulitis.
    *   Immunocompromised patients (Diabetics).
    *   Valvular heart disease.
*   **Supportive:** Analgesics, Sitz bath, Laxatives (to avoid constipation and straining).

---

## Complications

1.  **[[Fistula-in-ano]]:** The most common sequela (up to 40-50%). Persistent purulent discharge after drainage indicates a fistula.
2.  **Recurrence:** Due to inadequate drainage or undiagnosed fistula.
3.  **Necrotizing Fasciitis ([[Fournier's Gangrene]]):** Synergistic gangrene of the perineum and scrotum, especially in diabetics. A surgical emergency.
4.  **Incontinence:** If the anal sphincter is damaged during drainage.
5.  **Bacteremia/Sepsis**.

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
