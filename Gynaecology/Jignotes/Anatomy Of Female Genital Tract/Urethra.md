---
status: pending
tags: []
subject: Gynaecology
topic: Anatomy Of Female Genital Tract
up: 7
---

# Urethra

### **Anatomy of the Female Urethra**

The [[female urethra]] is a short, tubular structure that serves as the excretory channel for urine, extending from the neck of the [[urinary bladder]] to the exterior. Anatomically, it is intimately associated with the anterior wall of the [[vagina]].

---

### **Dimensions and Location**

*   **Length:** Approximately **4 cm** (1.5 inches). This short length significantly predisposes females to ascending [[Treatment of Urinary Tract Infections|urinary tract infections]].
*   **Diameter:** Approximately **6 mm**.
*   **Extent:** It extends from the **internal urethral orifice** at the bladder neck to the **external urethral orifice** (meatus) in the vestibule.
*   **Direction:** It runs downwards and forwards in a slight curve, with the concavity directed forwards.

---

### **Course and Relations**

The urethra is situated behind the symphysis pubis and is embedded in the anterior vaginal wall.

*   **Proximal (Upper) Half:** Separated from the anterior vaginal wall by loose areolar tissue.
*   **Distal (Lower) Half:** Firmly embedded within the anterior vaginal wall.
*   **Anterior Relation:** The space of Retzius (prevesical space) containing loose fatty tissue lies between the urethra and the symphysis pubis.
*   **Posterior Relation:** The anterior wall of the vagina.
*   **Termination:** Opens into the vestibule of the vagina, anterior to the vaginal orifice and approximately **2.5 cm below the clitoris**.

> [!warning] Diagram Alert
> Sagittal section of the female pelvis showing the relationship of the urethra to the bladder, pubic symphysis, and anterior vaginal wall

---

### **Structure and Histology**

The wall of the urethra consists of muscular, submucous, and mucous coats.

#### **1. Mucous Membrane (Epithelium)**
The lining epithelium changes as it descends:
*   **Proximal (Upper) 2/3rd:** Lined by **stratified transitional epithelium** (urothelium), continuous with the bladder.
*   **Distal (Lower) 1/3rd:** Lined by **stratified squamous epithelium**, continuous with the vulva.

#### **2. Submucosa**
*   This layer is composed of loose connective tissue rich in elastic fibers.
*   It contains a prominent **plexus of veins**, giving it a spongy, erectile appearance (corpus spongiosum of the female urethra).

#### **3. Muscular Coat**
Arranged in two layers of smooth muscle:
*   **Inner Layer:** Longitudinal muscle fibers.
*   **Outer Layer:** Circular muscle fibers.

---

### **Urethral Glands (Paraurethral Glands)**

Numerous small tubular glands open into the urethral lumen.

*   **Skene's Glands (Paraurethral Glands):** These are the two largest glands.
    *   **Location:** They lie in the submucosa of the distal urethra.
    *   **Opening:** Their ducts opens into the vestibule or on the posterior wall of the external urethral meatus.
    *   **Homology:** They are homologous to the **[[prostate gland]]** in males.
    *   **Clinical Significance:** Common site for harboring chronic infection (e.g., [[Gonorrhea]]) and may form cysts or abscesses.

---

### **Sphincter Mechanism**

Continence in the female depends on a complex interaction of smooth and striated muscles.

| Feature | **Internal Sphincter (Intrinsic)** | **External Sphincter (Extrinsic)** |
| :--- | :--- | :--- |
| **Muscle Type** | **Smooth muscle** (Involuntary) | **Striated muscle** (Voluntary) |
| **Location** | At the bladder neck and proximal urethra. | Surrounds the middle third of the urethra. |
| **Composition** | Continuation of the detrusor muscle. | **Sphincter urethrae** (Rhabdosphincter).<br>Also supported by **Compressor urethrae** and **Urethrovaginal sphincter**. |
| **Function** | Maintains resting closure pressure. | Provides voluntary control and additional closure pressure during stress (coughing, sneezing). |
| **Pelvic Floor Role** | N/A | The **pubourethralis** part of the levator ani supports the distal urethra. |

> [!warning] Diagram Alert
> Coronal view of the bladder neck and urethra illustrating the intrinsic and extrinsic sphincter mechanisms

---

### **Vascular and Nerve Supply**

#### **Arterial Supply**
*   **Proximal Urethra:** Supplied by the **inferior vesical artery**.
*   **Middle/Distal Urethra:** Supplied by the **vaginal artery**.
*   **Distal-most part:** Branches from the **internal pudendal artery** (artery of the bulb).

#### **Venous Drainage**
*   Veins drain into the **vesical venous plexus** and the **internal pudendal vein**.

#### **Lymphatic Drainage**
*   **Proximal:** Drains to the **internal iliac lymph nodes**.
*   **Distal:** Drains to the **[[superficial inguinal lymph nodes]]**.

#### **Nerve Supply**
*   **Somatic (Voluntary):** **Pudendal nerve** (S2, S3, S4) supplies the external sphincter.
*   **Autonomic:**
    *   **Parasympathetic:** From S2, S3, S4 (causes micturition via detrusor contraction).
    *   **Sympathetic:** From L1, L2 (Inferior hypogastric plexus).

**Mnemonic for Nerve Root Value:**
*"**S**2, **S**3, **S**4 keeps the **S**tool and **S**tream off the **S**tudio floor"* (Innervates pelvic diaphragm and sphincters).

---

### **Clinical Correlation**

1.  **Urinary Tract Infection (UTI):** Due to the short length (4 cm) and proximity to the anal canal, females are more prone to ascending infections (cystitis/pyelonephritis).
2.  **Catheterization:** The urethra is distensible and can easily accommodate a catheter; however, strict aseptic technique is required to prevent iatrogenic infection.
3.  **Stress Urinary Incontinence:** Damage to the pelvic floor muscles (levator ani) or the pubourethral ligaments during childbirth can lead to urethral hypermobility and leakage of urine during increased intra-abdominal pressure.
4.  **Urethral Caruncle:** A benign, red, raspberry-like polypoid mass at the external urethral meatus, common in postmenopausal women due to [[estrogen]] deficiency.
5.  **Urethrovaginal Fistula:** Abnormal communication between the urethra and vagina, often caused by obstructed labor (pressure necrosis) or surgical trauma.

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
