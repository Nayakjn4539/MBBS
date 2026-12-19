---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 669
---

# Anal Canal

### Gross Anatomy and Location
The Anal Canal is the terminal portion of the gastrointestinal tract, situated below the level of the pelvic diaphragm. It lies within the anal triangle of the perineum, flanked on either side by the fat-filled ischioanal fossae. In adults, the canal is approximately 3.8 to 5 cm long, with the anterior wall being slightly shorter than the posterior wall. It begins at the anorectal junction and terminates at the anal orifice, where its mucosal lining becomes continuous with the perianal skin. 

> [!warning] Diagram Alert
> coronal section of the anal canal showing its interior mucosal features, venous plexuses, and surrounding sphincters

### Interior of the Anal Canal
The interior of the canal is divided into three distinct zones based on their structure, epithelial lining, and developmental origin.

**1. Upper Mucous Part**
*   **Length & Origin:** Approximately 15 mm long and derived from the endoderm.
*   **Epithelium:** Lined by simple columnar epithelium.
*   **Anal Columns of Morgagni:** This region features 6 to 10 longitudinal mucosal folds called anal columns, which contain the terminal radicles of the superior rectal vein and artery.
*   **Anal Valves & Sinuses:** The lower ends of the anal columns are united by crescentic mucosal folds called anal valves. The spaces situated just above these valves are known as anal sinuses, into which the mucin-secreting anal glands open.

**2. Middle Part (Transitional Zone / Pecten)**
*   **Length & Origin:** Approximately 15 mm long. 
*   **Epithelium:** Lined by non-keratinized stratified squamous epithelium.
*   **Features:** It lacks anal columns and has a characteristic bluish appearance due to the dense internal rectal venous plexus situated in the underlying submucosa.
*   **Boundaries:** The upper limit is the Pectinate line (formed by the continuous line of anal valves). The lower limit is a whitish demarcation known as the *white line of Hilton*, which corresponds to the interval between the lower border of the [[Internal anal sphincter]] and the subcutaneous part of the [[External anal sphincter]].

**3. Lower Cutaneous Part**
*   **Length & Origin:** Approximately 8 mm long and derived from the ectoderm.
*   **Epithelium:** Lined by keratinized stratified squamous epithelium (true skin).
*   **Features:** It contains sebaceous glands, apocrine sweat glands, and hair follicles.

### Musculature of the Anal Canal
The anal canal is heavily guarded by a sphincter complex that maintains faecal continence.

*   **Internal Anal Sphincter:** An involuntary sphincter formed by the thickened circular smooth muscle coat of the gut. It surrounds the upper three-fourths (approx. 30 mm) of the anal canal, extending from the anorectal junction down to the white line of Hilton. It is contracted by sympathetic nerves and relaxed by parasympathetic nerves.
*   **External Anal Sphincter:** A voluntary sphincter composed of skeletal muscle that surrounds the entire length of the anal canal. It is anatomically divided into deep, superficial, and subcutaneous parts. It receives somatic innervation from the inferior rectal nerve and the perineal branch of the fourth sacral nerve.
*   **Anorectal Ring:** A prominent muscular ring at the anorectal junction, formed by the fusion of the puborectalis muscle, the deep part of the external anal sphincter, and the internal anal sphincter. It is easily palpable during a digital rectal examination and is absolutely critical for maintaining continence; its surgical division results in permanent faecal incontinence.

### Neurovascular Supply and Lymphatic Drainage
The Pectinate line serves as a critical anatomical "watershed" dividing the anal canal into two distinct halves with completely different neurovascular and lymphatic profiles.

| Feature | Above the Pectinate Line | Below the Pectinate Line |
| :--- | :--- | :--- |
| **Arterial Supply** | Superior rectal artery (branch of inferior mesenteric artery) | Inferior rectal artery (branch of internal pudendal artery) |
| **Venous Drainage** | Superior rectal vein, draining into the portal system | Inferior rectal vein, draining into the systemic caval system |
| **Lymphatic Drainage** | Internal iliac lymph nodes | Superficial inguinal lymph nodes |
| **Nerve Supply** | Autonomic nerves (Sympathetic L1-L2; Parasympathetic S2-S4) | Somatic nerves (Inferior rectal nerve S2-S4) |
| **Sensory Modalities** | Sensitive only to stretch, ischaemia, and spasm | Highly sensitive to pain, touch, temperature, and pressure |

### Embryological Development
*   **Upper Part:** The proximal 15 mm of the anal canal develops from the primitive anorectal canal, which is derived from the endodermal cloaca.
*   **Lower Part:** The distal segment (below the pectinate line) is formed from an ectodermal invagination called the proctodeum or anal pit. 

### Clinical Anatomy
*   **[[Haemorrhoids]] (Piles):** Internal piles are painless, saccular dilatations of the internal rectal venous plexus situated above the pectinate line. Because they are innervated by autonomic nerves, they do not cause pain but can bleed profusely (bright red blood) during defaecation. External piles occur below the pectinate line and are extremely painful because of their somatic nerve supply.
*   **Fissure in Ano:** A painful longitudinal tear or ulcer in the mucosa of the lower anal canal, usually caused by the passage of hard, dry stool tearing an anal valve. Due to the rich somatic sensory innervation below the pectinate line, this condition is excruciatingly painful and leads to severe spasm of the anal sphincters.
*   **Fistula in Ano:** An abnormal epithelialized track connecting the lumen of the anal canal to the perianal skin. Most fistulae originate from an infection in the anal glands (located in the intersphincteric space), which subsequently forms an abscess that ruptures to the exterior.

> **Mnemonic for Primary Internal Piles:**
> To remember the anatomical positions of the three primary internal haemorrhoids (based on the superior rectal vein radicles) when viewing a patient in the lithotomy position, think of the odd hours before noon: **3, 7, and 11 o'clock**.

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
