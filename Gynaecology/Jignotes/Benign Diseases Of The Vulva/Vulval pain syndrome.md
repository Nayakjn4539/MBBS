---
status: pending
tags: []
subject: Gynaecology
topic: Benign Diseases Of The Vulva
up: 204
---

# Vulval Pain Syndrome (Vulvodynia)

### Definition and Overview
**Vulval Pain Syndrome**, often referred to as Vulvodynia, acts as an umbrella term for chronic vulvar discomfort characterized by burning, stinging, irritation, or rawness. It is a diagnosis of exclusion, established when no infection (e.g., [[Candidiasis]], Herpes), inflammation (e.g., [[Lichen planus]]), neoplasia, or neurological disorder can be identified.

### Classification
Current terminology classifies vulval pain based on the location and the provoking factors:

1.  **Localized Vulvodynia:**
    *   Pain is confined to a specific area, most commonly the vestibule (formerly known as Vulvar Vestibulitis Syndrome).
    *   **Provoked Vestibulodynia (PVD):** This is the most common cause of dyspareunia in young women. Pain is triggered by touch or pressure (e.g., tampon insertion, intercourse, tight clothing).

2.  **Generalized Vulvodynia:**
    *   Pain involves the entire vulva.
    *   Often spontaneous (unprovoked) but can be exacerbated by touch.

### Etiology and Pathophysiology
The exact cause is multifactorial, involving a complex interplay of:
*   **Peripheral Sensitization:** Proliferation of nerve fibers in the vestibular mucosa.
*   **Central Sensitization:** Altered pain processing in the central nervous system.
*   **Pelvic Floor Dysfunction:** Hypertonicity or spasm of the Levator ani muscles is a common concomitant finding.
*   **Psychological Factors:** Anxiety, stress, and past trauma can amplify pain perception.
*   **Neuropathic Causes:** Injury to the Pudendal nerve (Pudendal Neuropathy) from surgery, childbirth, or chronic constipation.

### Clinical Features
*   **Cardinal Symptom:** Burning pain or rawness.
*   **Dyspareunia:** Superficial pain during entry (common in PVD).
*   **Allodynia:** Pain resulting from a stimulus that does not normally provoke pain (e.g., light touch of a cotton swab).
*   **Associated Symptoms:** Dysuria, burning with semen ejaculation, or lingering pain after intercourse.

### Diagnostic Evaluation
A thorough history and physical examination are required to rule out organic causes.

#### 1. History Taking
*   **Duration and Nature:** Acute vs. Chronic.
*   **Triggers:** Sexual intercourse, bicycle riding, tight clothing.
*   **Sexual History:** Use of lubricants, history of abuse (requires sensitivity).
*   **Hygiene Habits:** Douching, use of irritants.

#### 2. Physical Examination
*   **Inspection:** Rule out dermatoses (e.g., [[Lichen sclerosus]], Lichen planus), ulcers, or atrophy.
*   **Cotton Swab Test (Q-Tip Test):**
    *   **Procedure:** Gentle palpation of the vestibule with a moist cotton swab.
    *   **Purpose:** To map areas of **allodynia** and distinguish between localized (vestibular) and generalized pain.
    *   Patients with PVD typically show tenderness at the posterior vestibule (4 o'clock and 8 o'clock positions).
*   **Single-Digit Exam:** Evaluate pelvic floor muscle tone for hypertonicity or trigger points in the Levator ani.

#### 3. Pudendal Neuropathy Assessment (Nantes Criteria)
If nerve entrapment is suspected, the **Nantes criteria** are used for diagnosis:
1.  Pain in the territory of the **pudendal nerve** (clitoris, distal urethra, labia, perineum, anus).
2.  Pain is worsened by **sitting**.
3.  Patient is **not** awakened by pain at night.
4.  **No** objective sensory loss on clinical exam.
5.  Pain resolution with a diagnostic [[Analgesia and anesthesia in Obstetrics#Pudendal Nerve Block|Pudendal nerve block]].

### Management
Management is often multidisciplinary, following the **biopsychosocial model**.

#### 1. The PLISSIT Model
This model is effective for addressing sexual dysfunction related to pain,,:
*   **P (Permission):** Validate the patient's pain; confirm it is a real physiological condition.
*   **LI (Limited Information):** Educate about anatomy, chronic pain mechanisms, and the non-sexual nature of the pain triggers.
*   **SS (Specific Suggestions):**
    *   Avoid irritants (soaps, douches).
    *   Use of lubricants.
    *   Pelvic floor relaxation techniques.
    *   Focus on non-penetrative intimacy.
*   **IT (Intensive Therapy):** Referral for psychological counseling, physical therapy, or sex therapy if simple measures fail.

#### 2. Physical and Desensitization Therapy
*   **Vaginal Dilators/Inserts:** A series of graded inserts to gradually stretch and desensitize the introitus. The patient controls the pace to reduce anxiety.
*   **Pelvic Floor Physiotherapy:** To treat vaginismus and hypertonic muscles.
*   **Mirror Biofeedback:** Encouraging the patient to view the anatomy to reduce fear and gain control.

#### 3. Pharmacological Treatment
*   **Topical Agents:**
    *   **Lidocaine (2% to 5%):** Applied to the vestibule 15–30 minutes prior to intercourse or periodically to reduce sensitivity.
    *   **Estrogen Cream:** If atrophic changes are present (postmenopausal women).
*   **Systemic Agents:**
    *   **Tricyclic Antidepressants (TCAs):** E.g., Amitriptyline; used for neuropathic pain modulation.
    *   **Anticonvulsants:** E.g., [[Gabapentin]]; for nerve stabilization.

#### 4. Interventional and Surgical Options
*   **Trigger Point Injections:** Injection of local anesthetic into myofascial trigger points in the pelvic floor.
*   **Pudendal Nerve Block:** Diagnostic and therapeutic for pudendal neuralgia.
*   **Surgery (Vestibulectomy):** Excision of the vestibular mucosa. This is a *last resort* for localized provoked vestibulodynia refractory to all other treatments.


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
