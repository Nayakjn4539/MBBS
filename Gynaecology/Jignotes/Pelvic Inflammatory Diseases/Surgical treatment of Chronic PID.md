---
status: pending
tags: []
subject: Gynaecology
topic: Pelvic Inflammatory Diseases
up: 224
---

# Surgical treatment of Chronic PID

# Surgical Management of Chronic Pelvic Inflammatory Disease (PID)

Chronic [[pelvic inflammatory disease]] (PID) is a long-term sequela of acute infection, often resulting in structural damage to the reproductive organs. It commonly presents as [[chronic pelvic pain]] (CPP), [[dyspareunia]], congestive [[dysmenorrhea]], menstrual abnormalities, or infertility. When medical management fails or specific structural pathologies are present, surgical intervention becomes necessary.

### Indications for Surgery
Surgery is indicated in chronic PID when the patient presents with:
*   **Persistent Symptoms:** Chronic pain or mass that does not respond to antibiotic or anti-inflammatory therapy.
*   **Structural Damage:** Presence of hydrosalpinx, pyosalpinx, or a tubo-ovarian mass.
*   **Infertility:** Tubal factor infertility caused by adhesions or occlusion.
*   **Frozen Pelvis:** Severe adhesions involving the uterus, adnexa, and bowel.
*   **Diagnosis Uncertainty:** To confirm the diagnosis when clinical features are ambiguous.

---

### Surgical Approaches

The choice of surgical approach depends on the severity of the disease, the skill of the surgeon, and the patient's desire for fertility.

#### 1. Laparoscopy
Laparoscopy is considered the **gold standard** for the diagnosis of PID and is the preferred modality for surgical management in many cases.
*   **Advantages:** Minimally invasive, better visualization of adhesions, shorter recovery time.
*   **Findings:** It may reveal dilated hyperemic tubes, pyosalpinx, tubo-ovarian mass, or adhesions (e.g., **Fitz-Hugh-Curtis syndrome** showing "violin string" adhesions between the liver capsule and peritoneum).
*   **Procedures performed:** Adhesiolysis, drainage of abscesses, or removal of damaged adnexa.

#### 2. Laparotomy
Open surgery (laparotomy) is reserved for cases where laparoscopic management is not feasible or safe.
*   **Indications:** Dense adhesions, "frozen pelvis" where anatomy is distorted, or rupture of a large abscess.
*   **Procedure:** Allows for extensive adhesiolysis and removal of organs (hysterectomy or salpingo-oophorectomy) if required.

#### 3. Colpotomy
*   **Indication:** Used specifically for the drainage of a pelvic abscess that is pointing into the pouch of Douglas.
*   **Procedure:** An incision is made through the posterior vaginal fornix to drain the pus. This is often done when a fullness or bogginess is felt in the pouch of Douglas on examination.

---

### Specific Surgical Procedures

The extent of surgery depends on the patient's age and desire for fertility.

| Procedure | Description | Indication |
| :--- | :--- | :--- |
| **Adhesiolysis** | Separation of adhesions binding the uterus, tubes, ovaries, and bowel. | Chronic pelvic pain due to adhesions; to restore mobility of organs. |
| **Salpingo-oophorectomy** | Removal of the fallopian tube and ovary (unilateral or bilateral). | Unilateral adnexectomy if disease is confined to one side; bilateral if extensive damage or abscess is present. |
| **[[Hysterectomy]]** | Removal of the uterus (often with B/L salpingo-oophorectomy). | Severe chronic disease with intractable pain in women who have completed their family. |
| **Drainage** | Evacuation of pus or fluid. | Pelvic abscess or pyosalpinx. |

> [!warning] Diagram Alert
> anatomical illustration showing a "frozen pelvis" with dense adhesions between the uterus, ovaries, and sigmoid colon

---

### Management of Specific Sequelae

#### 1. Hydrosalpinx
A hydrosalpinx is a distended fallopian tube filled with fluid, often appearing retort-shaped.
*   **Diagnosis:**
    *   **Clinical:** Adnexal mass felt through lateral fornices; groove felt between mass and uterus.
    *   **Ultrasound:** Shows a dilated tube with incomplete septa ("beads on a string" or "cogwheel" appearance).
*   **Surgical Management:**
    *   **Salpingectomy:** Removal of the tube is often recommended before in vitro fertilization (IVF) as hydrosalpinx fluid can be toxic to the embryo and reduce implantation rates.
    *   **Salpingostomy:** Creating a new opening in the tube (less common now due to high recurrence and ectopic risk).

#### 2. Tubo-Ovarian Mass/Abscess
*   **Definition:** An inflammatory mass involving the fallopian tube and ovary, often adhering to surrounding structures.
*   **Management:**
    *   If the mass persists despite medical treatment or if it ruptures, surgical intervention is mandatory.
    *   **Technique:** Laparoscopic drainage or removal (adnexectomy) is preferred. Care must be taken to avoid injury to the bowel and ureters due to dense adhesions.

#### 3. Chronic Pelvic Pain (CPP)
*   **Pathophysiology:** Pain arises from adhesions formed by the inflammatory process or local production of pain-modulating substances.
*   **Surgery:** Laparoscopic adhesiolysis can relieve pain in selected cases where adhesions restrict organ mobility. However, pain may persist if it is neuropathic or central in origin.

---

### Key Points for Exam
*   **Clinical Signs of Chronic PID:** Fixed, retroverted, tender uterus; adnexal tenderness; palpable pelvic mass; "frozen pelvis".
*   **First-line Surgical Approach:** Laparoscopy is preferred over laparotomy for both diagnosis and treatment.
*   **Drainage:** A fullness in the pouch of Douglas suggests a pelvic abscess accessible via **posterior colpotomy**.
*   **Fertility:** Surgery for restoration of fertility (corrective tuboplasty) is generally **contraindicated** in genital tuberculosis; IVF is the treatment of choice in such cases.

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
