---
status: pending
tags: []
subject: Surgery
topic: Abdomen-Rectum And Anus
up: 394
---

# Fistula-in-Ano

### Definition
A fistula-in-ano is an abnormal hollow track lined by granulation tissue connecting a primary opening inside the anal canal to a secondary opening in the perianal skin. It typically results from a pre-existing anorectal abscess that has burst spontaneously or was inadequately drained.

**Distinction from Sinus:**
*   **Fistula:** Communicates between two epithelial-lined surfaces (e.g., rectum and skin).
*   **Sinus:** A blind track leading from an epithelial surface into surrounding tissues.

---

### Atiology and Pathogenesis
The majority of fistulas are **cryptoglandular** in origin (90%), arising from infection of the anal glands located in the intersphincteric space.

#### Causes
*   **Congenital:** Rare.
*   **Traumatic:** Foreign body, instrumental, or obstetric injury.
*   **Inflammatory:** [[Crohn's disease]], [[Ulcerative colitis]], [[Tuberculosis]] (TB), [[Actinomycosis]], [[Lymphogranuloma venereum]] (LGV).
*   **Neoplastic:** Carcinoma of the rectum or anal canal (especially colloid carcinoma), Leukaemia.

**Mnemonic for Causes: C-C-C-T**
*   **C**rohn's
*   **C**ryptoglandular (Most common)
*   **C**arcinoma
*   **T**rauma/TB

---

### Classification systems

#### 1. Clinical Classification (Relationship to Anorectal Ring)
*   **Low-level Fistula:** The internal opening is below the anorectal ring. These are easier to treat and can often be laid open without risking incontinence.
*   **High-level Fistula:** The internal opening is at or above the anorectal ring. Treatment is difficult and carries a high risk of incontinence.

#### 2. Parks' Classification (Anatomical)
Based on the relationship of the track to the external sphincter,:
1.  **Intersphincteric (Most common):** Track passes within the intersphincteric space.
2.  **Trans-sphincteric:** Track crosses the external sphincter.
3.  **Suprasphincteric:** Track passes above the external sphincter but below the puborectalis muscle.
4.  **Extrasphincteric:** Track passes from the rectum to the perineal skin, completely bypassing the sphincters (often due to trauma or pelvic pathology).

> [!warning] Diagram Alert
> Draw a coronal section of the anal canal showing the four types of Park's classification relative to the internal and external sphincters and levator ani

---

### Clinical Features

#### Symptoms
*   **Discharge:** Seropurulent, purulent, or bloody discharge. It causes staining of undergarments and skin irritation.
*   **Pain:** Usually absent unless the external opening closes, leading to abscess formation (throbbing pain).
*   **Pruritus ani:** Itching due to constant moisture and irritation.
*   **Recurrent abscess:** History of swelling that bursts and relieves pain.

#### Signs
*   **Inspection:**
    *   **External opening:** Usually seen as a small, raised papule of granulation tissue with discharge.
    *   **Multiple openings:** Suggests complex pathology like Tuberculosis, Crohn's disease, or Lymphogranuloma venereum ("Watering-can perineum").
*   **Palpation:**
    *   A cord-like indurated track may be felt.
    *   **Digital Rectal Examination (DRE):** The internal opening may be palpable as a button-like induration or depression, most commonly in the posterior midline.

---

### Goodsall’s Rule
This rule helps predict the location of the internal opening based on the position of the external opening.

| Position of External Opening | Trajectory of Fistula Track | Location of Internal Opening |
| :--- | :--- | :--- |
| **Anterior** to the Transverse Anal Line | **Straight/Radial** course | Opens directly into the anal canal radially |
| **Posterior** to the Transverse Anal Line | **Curved** course | Opens in the **midline posterior** anal canal |
| **Anterior** but >3 cm from anal verge | **Curved** course | Opens in the **midline posterior** anal canal (Exception) |

> [!warning] Diagram Alert
> Draw the anal verge with a transverse line. Show anterior openings going straight in, and posterior openings curving to the 6 o'clock position. Show the 'Long Anterior Fistula' exception curving back

---

### Special Investigations

| Investigation | Indication/Findings |
| :--- | :--- |
| **MRI (Magnetic Resonance Imaging)** | **Gold standard** for complex/recurrent fistulas. Defines the track and relationship to sphincters accurately. |
| **Endoanal Ultrasound (EAUS)** | Useful to assess sphincter integrity and define tracks. Hydrogen peroxide enhancement increases accuracy. |
| **Fistulogram** | Injection of radio-opaque fluid (lipiodol). Useful for extra-sphincteric or high tracks. |
| **Proctoscopy/Sigmoidoscopy** | Mandatory to rule out proximal disease like **[[Proctitis]]** or **[[Inflammatory Bowel Disease]]**. |
| **Examination Under Anaesthesia (EUA)** | Often required for definitive assessment and concurrent treatment. |
| **Biopsy** | Taken from the track/edge to rule out **Tuberculosis** or **Carcinoma**. |

---

### Specific Types

#### Tuberculous Fistula
*   **Appearance:** Multiple fistulas, pale granulation tissue, watery discharge.
*   **Induration:** Absent (unlike pyogenic fistulas).
*   **Treatment:** Antituberculous chemotherapy. Surgery is minimal.

#### Carcinomatous Fistula
*   Associated with mucinous adenocarcinoma (colloid carcinoma).
*   Prognosis is generally poor.

---

### Management
The goal is to eliminate the fistula while preserving anal continence.

#### 1. Low Fistulas (Simple)
*   **Fistulotomy (Laying open):** The track is laid open, granulation tissue curetted, and the wound allowed to heal by secondary intention. This is the treatment of choice for low fistulas.
*   **Fistulectomy:** Excision of the entire fistulous track. Not commonly preferred over fistulotomy due to larger wounds.

#### 2. High/Complex Fistulas
*   **Seton Placement:**
    *   **Loose Seton:** A thread (silk/vascular loop) passed through the fistula to allow drainage and prevent abscess formation (preserves sphincter).
    *   **Cutting Seton:** Tightened periodically to slowly cut through the muscle, allowing fibrosis to anchor the edges and prevent retraction (risk of incontinence exists).
*   **LIFT (Ligation of Intersphincteric Fistula Tract):** Ligation of the track in the intersphincteric space. Sphincter-sparing procedure.
*   **Advancement Flap:** Mobilizing a flap of mucosa/submucosa to cover the internal opening.
*   **Fibrin Glue/Plugs:** Injection of glue or insertion of a biologic plug. Low success rates but low morbidity.
*   **VAAFT (Video-Assisted Anal Fistula Treatment):** Minimally invasive technique to visualize and treat the track.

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
