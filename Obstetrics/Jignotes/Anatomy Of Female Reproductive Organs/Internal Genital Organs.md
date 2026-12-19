---
status: pending
tags: []
subject: Obstetrics
topic: Anatomy Of Female Reproductive Organs
up: 2
---

# Internal Genital Organs

### Vagina
The vagina is a distensible fibromuscular canal connecting the uterine cavity with the exterior at the [[vulva]]. 

*   **Dimensions**: The anterior wall is 7.5 cm in length, and the posterior wall is 9 cm in length. 
*   **Structure**: On cut section, the vaginal canal appears H-shaped. 
*   **Fornices**: The upper vagina is separated by the cervix into anterior, posterior, and lateral vaginal fornices. The deepest fornix is the posterior fornix, and the shallowest is the anterior fornix.

#### Relations of the Vagina
The anatomical relations of the vagina are highly tested and clinically significant.

| Aspect | Anatomical Relations |
| :--- | :--- |
| **Anterior** | Upper third: [[Urinary bladder]] <br> Lower two-thirds: [[Female urethra]] |
| **Posterior** | Upper third: Pouch of Douglas <br> Middle third: Ampulla of rectum <br> Lower third: Perineal body |
| **Lateral** | From above downwards: Mackenrodt’s ligament (pelvic cellular tissue), Levator ani muscle, Bulbocavernosus muscle, Vestibular bulb, Bartholin’s glands. |

**Mnemonic for Posterior Relations:**
Remember **P-A-P** (from top to bottom):
*   **P** = Pouch of Douglas
*   **A** = Ampulla of rectum
*   **P** = Perineal body

**Mnemonic for Lateral Relations:**
Remember **Medicos Love Books**:
*   **M**edicos = Mackenrodt’s ligament 
*   **L**ove = Levator ani muscle
*   **B**ooks = Bulbocavernosus muscle, Vestibular **b**ulb, **B**artholin’s glands

> [!warning] Diagram Alert
> sagittal section of the female pelvis showing the relations of the vagina, uterus, bladder, and rectum

---

### Cervix
The cervix is the lowermost, cylindrical part of the [[uterus]], extending from the histological internal os to the external os. It measures approximately 2.5 cm in length and diameter.

*   **Endocervix (Supravaginal part)**: Measures 1.25 cm. It is lined by a single layer of tall columnar epithelium and contains complex racemose glands that secrete alkaline mucus (pH 7.8).
*   **Exocervix (Portio vaginalis)**: Measures 1.25 cm and lies within the vagina. It is lined by nonkeratinized stratified squamous epithelium.
*   **Squamocolumnar junction**: Also known as the transformation zone, this is the area where columnar epithelium gradually changes to squamous epithelium. It is the most common site for cervical malignancy.

#### Lymphatic Drainage of the Cervix
**Mnemonic:** Remember **I-HOPE** you learn the cervical lymph nodes!
*   **I** = Internal iliac lymph nodes
*   **H** = Hypogastric lymph nodes
*   **O** = Obturator lymph nodes (Most common lymph node involved in [[Carcinoma of Cervix|cervical cancer]])
*   **P** = Presacral lymph nodes / Paracervical lymph nodes (First lymph node involved in cervical cancer, also known as ureteric lymph node)
*   **E** = External iliac lymph nodes

*Note: The cervix and all 4 fornices are closely related to the uterine vessels, Mackenrodt’s ligament, and the pelvic ureter.*

---

### Uterus
The uterus is a central pelvic organ with robust ligamentous support and rich vascularity.

*   **Supports**: Key supports include Mackenrodt’s ligaments, uterosacral ligaments, and vesicocervical ligaments, which are formed by the condensation of [[pelvic cellular tissue]] near the cervicovaginal junction. 
*   **Sensory Nerve Supply**: Uterine pain is transmitted via segments **T10 to L1**.
*   **Blood Supply**: Primarily supplied by the uterine artery (one on each side), which arises from the anterior division of the internal iliac artery. It anastomoses with the ovarian artery and vaginal artery. 
*   **Venous Drainage**: The venous channels correspond to the arterial course and drain into the internal iliac veins.
*   **Lymphatic Drainage**: Lymphatics from the fundus and upper part of the uterine body drain primarily into the para-aortic lymph nodes and external iliac lymph nodes.

---

### Fallopian Tube
The [[fallopian tubes]] are bilateral muscular conduits responsible for transporting the ovum and sperm. 
*   **Length**: Approximately 4 inches (10–12 cm).

#### Anatomical Parts and Clinical Significance
| Part | Anatomical Features | Clinical Pearls |
| :--- | :--- | :--- |
| **Interstitium (Intramural)** | 1.25 cm long, 1 mm diameter (narrowest part). Lacks longitudinal muscles; only circular muscles are present. | Acts as the anatomical sphincter of the tube. |
| **Isthmus** | Narrow, thick-walled segment adjacent to the uterine wall. | Most common site for tubal rupture in [[ectopic pregnancy]]. Most common site for [[tubectomy]]. |
| **Ampulla** | Widest and longest portion. | Most common site for tubal abortion. |
| **Infundibulum** | Trumpet-shaped distal end with fimbriae catching the ovum. | Primary site of ovum pickup. |

*Surgical Pearl:* The best prognosis for the reversibility/recanalization of the tube following sterilization is the **isthmo-isthmic** anastomosis.

---

### Ovaries
The ovaries are the primary female gonads responsible for gametogenesis and hormone production. 

*   **Structure**: The ovarian medulla consists of loose connective tissues, unstriped muscles, blood vessels, and nerves. It contains a small collection of cells called hilus cells, which are homologous to the interstitial cells of Leydig in the male testes.
*   **Blood Supply**: Supplied by the ovarian artery, a direct branch of the abdominal aorta.
*   **Venous Drainage**: Venous blood drains through the pampiniform plexus to form the ovarian veins. 
    *   **Right side**: Drains directly into the inferior vena cava.
    *   **Left side**: Drains into the left renal vein. 
    *   *Pathology Note:* Part of the venous blood from the placental site drains into the ovarian veins, making them a common site for [[thrombophlebitis]] in the puerperium.
*   **Lymphatic Drainage**: Drains into the para-aortic lymph nodes.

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
