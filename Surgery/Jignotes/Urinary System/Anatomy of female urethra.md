---
status: pending
tags: []
subject: Surgery
topic: Urinary System
up: 426
---

### Anatomy of the Female Urethra

> [!warning] Diagram Alert
> Sagittal section of the female pelvis showing the relationship of the urethra to the pubic symphysis anteriorly and the vagina posteriorly

The female urethra is a relatively short tubular structure that serves as a conduit for the elimination of urine from the body. Unlike the male urethra, it serves a strictly urinary function and is not part of the reproductive system.

#### 1. Gross Anatomy and Relations
*   **Length:** It is a short tube measuring approximately **4 cm** (range 3–4 cm) in length. This short length significantly predisposes females to ascending [[Treatment of Urinary Tract Infections|urinary tract infections]] and [[acute pyelonephritis]].
*   **Course:** It begins at the internal urethral orifice of the [[urinary bladder]] and runs downwards and forwards behind the symphysis pubis.
*   **Termination:** It opens at the external urethral meatus.
*   **Location of Meatus:** The external orifice is a vertical slit located in the vestibule of the vagina, situated **anterior** to the vaginal opening and about 2.5 cm **posterior** to the clitoris.
*   **Posterior Relation:** The urethra is embedded in the anterior wall of the [[vagina]]. This intimate relationship is clinically significant in the formation of urethrovaginal fistulas following obstetric trauma or surgery.

#### 2. Structure and Musculature
The wall of the urethra consists of mucous, submucous, and muscular layers.

*   **Mucosal Lining:**
    *   **Proximal:** Lined by transitional epithelium (urothelium), continuous with the bladder neck.
    *   **Distal:** Changes to stratified squamous epithelium near the external meatus.
*   **Sphincter Mechanism:**
    *   **Internal Sphincter:** Composed of smooth muscle (involuntary) at the bladder neck. It contributes to continence but is not the sole mechanism.
    *   **External Sphincter (Rhabdosphincter):** Composed of striated muscle (voluntary). It surrounds the membranous urethra and is part of the urogenital diaphragm. It is responsible for the voluntary control of micturition.

#### 3. Lymphatic Drainage
Knowledge of lymphatic drainage is crucial for understanding the spread of infections and malignancies (e.g., carcinoma of the urethra).

| Part of Urethra | Lymphatic Drainage |
| :--- | :--- |
| **Proximal Urethra** | Drains into the internal iliac lymph nodes |
| **Distal Urethra** | Drains into the [[superficial inguinal lymph nodes]] |

**Note:** Enlargement of inguinal lymph nodes may signify pathology in the distal urethra or external genitalia.

#### 4. Nerve Supply
The innervation coordinates micturition and continence.
*   **Somatic Supply:** The pudendal nerve (S2, S3, S4) supplies the voluntary external urethral sphincter.
*   **Autonomic Supply:**
    *   **Sympathetic:** From the inferior hypogastric plexus (T10-L2).
    *   **Parasympathetic:** From the pelvic splanchnic nerves (S2-S4). These fibers merge to supply the bladder and urethra.

#### 5. Clinical Applied Anatomy

*   **Catheterization:**
    *   Due to its location in the vestibule, the labia minora must be held apart to visualize the meatus adequately.
    *   During Foley's catheterization, the catheter is inserted until the "hilt" to ensure it is in the bladder before inflating the balloon, although the female urethra is short, verifying urine flow is essential to prevent inflating the balloon within the urethra.

*   **Urinary Tract Infections (UTI):**
    *   The short length (4 cm) and proximity to the anal canal make females more susceptible to [[cystitis]] and ascending infections compared to males (urethra ~18-20 cm).

*   **Urethral Caruncle:**
    *   A benign, red, raspberry-like pedunculated lesion arising from the posterior lip of the external meatus.
    *   Commonly seen in post-menopausal women due to hypooestrogenism or urethral prolapse. It can present with spotting or dysuria.

*   **Urethral Diverticulum:**
    *   An outpouching of the urethra, usually from the posterior wall.
    *   It may contain urine or infected material and appears bright on MRI.
    *   **Mnemonic for Symptoms (The 3 D's):**
        *   **D**ysuria
        *   **D**ribbling (post-void)
        *   **D**yspareunia

*   **Stress Incontinence:**
    *   Weakness of the pelvic floor (levator ani) and loss of the urethro-vesical angle can lead to stress urinary incontinence (SUI).
    *   Examination involves asking the patient to cough to demonstrate urinary leakage (stress test).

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
