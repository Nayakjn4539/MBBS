---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Organs
up: 716
---

# Female Urethra

### Gross Anatomy & Location

The female urethra is a short, muscular tube functioning solely for urination, unlike the male urethra which serves both the urinary and reproductive systems. 

*   **Dimensions:** It is approximately 4 cm in length and 6 mm in diameter in adults. 
*   **Course:** It begins at the internal urethral orifice of the [[urinary bladder]], located opposite the middle of the pubic symphysis. It runs anteroinferiorly behind the pubic symphysis and is firmly embedded in the anterior wall of the [[vagina]]. It crosses the perineal membrane before terminating.
*   **External Urethral Orifice:** The urethra ends at an anteroposterior slit with prominent margins. This orifice is situated in the vestibule of the vagina, directly anterior to the vaginal opening and approximately 2.5 cm posterior to the glans clitoridis. 

> [!warning] Diagram Alert
> sagittal section of the female pelvis showing the location and relations of the female urethra urinary bladder and vagina

**Mnemonic for Anterior-to-Posterior Pelvic Relations in Females:**
**S U V**e**R**
*   **S**ymphysis (Pubic)
*   **U**rethra
*   **V**agina
*   **R**ectum

### Internal Features

Except during the passage of urine, the anterior and posterior walls of the urethra are apposed. 
*   **Urethral Crest:** The mucosal lining is thrown into longitudinal folds. The most prominent fold, located on the posterior wall, is known as the urethral crest.
*   **Urethral Lacunae & Glands:** The mucosa features minute, pit-like recesses called *lacunae* and numerous small mucous-secreting periurethral glands. 
*   **Paraurethral (Skene’s) Glands:** Homologous to the male prostate, these glands group together on each side near the distal end of the urethra. Their ducts (paraurethral ducts) open at the lateral margins of the external urethral orifice. 

### Sphincter Mechanism

*   **Internal Sphincter:** Females lack a well-defined circular smooth muscle collar at the bladder neck, meaning women do not possess a true internal urethral sphincter (lissosphincter) comparable to the preprostatic sphincter found in males. 
*   **External Urethral Sphincter:** Forms the primary distal sphincter mechanism. It is composed of a striated muscle sheath surrounding the urethra and is anatomically separate from the adjacent pubourethralis fibers of the levator ani muscle.

### Microanatomy (Histology)

The urethral wall is composed of a mucosal layer, a highly vascularized lamina propria, and a muscular coat.

| Layer | Histological Features |
| :--- | :--- |
| **Mucosa (Proximal)** | Lined by transitional epithelium (urothelium), identical in appearance to the bladder neck. |
| **Mucosa (Distal)** | Transitions to non-keratinized stratified squamous epithelium. It becomes keratinized at the external urethral orifice where it joins the vestibular skin. |
| **Lamina Propria** | Bulky, loose fibroelastic connective tissue containing highly vascularized thin-walled veins. It possesses abundant elastic fibers oriented both longitudinally and circularly. |
| **Muscularis** | Outer sheath of striated muscle (external sphincter) and an inner layer of smooth muscle. |

### Neurovascular Supply

*   **Arterial Supply:** Branches of the superior vesical and vaginal arteries.
*   **Venous Drainage:** Venous plexuses within the lamina propria drain into the internal iliac veins.
*   **Nerve Supply:** 
    *   *Somatic & Sensory:* Fine sensory nerve plexuses in the lamina propria are derived from the [[pudendal nerve]].
    *   *Autonomic:* Parasympathetic supply arises from the pelvic splanchnic nerves (S2-S4). Sympathetic postganglionic fibers arise from the nerve plexuses surrounding the vaginal arteries.

### Embryology

*   **Origin:** The female urethra is primarily formed from the vesicourethral portion of the endodermal cloaca and the incorporated caudal ends of the mesonephric ducts. The distal-most segment receives a small contribution from the pelvic part of the definitive urogenital sinus.
*   **Homology:** It is developmentally homologous to the prostatic part of the male urethra that lies proximal to the opening of the prostatic utricle.

### Clinical Anatomy

*   **Catheterization:** Because the female urethra is only 4 cm long, straight, and lacks the curvatures of the 18–20 cm male urethra, urinary catheterization is significantly easier to perform.
*   **Urethrocoele:** Weakness of the pelvic floor and supportive ligaments can cause prolapse of the anterior vaginal wall, dragging the urethra downward and leading to a urethrocoele, which frequently results in stress urinary incontinence.
*   **Fistula Formation:** Obstetric trauma or surgical injury can create abnormal communications between the urethra and the vagina, leading to a urethrovaginal fistula.
*   **Urethral Diverticula:** The minute pit-like lacunae along the urethral lumen can become obstructed or infected, giving rise to cyst-like urethral diverticula.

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
