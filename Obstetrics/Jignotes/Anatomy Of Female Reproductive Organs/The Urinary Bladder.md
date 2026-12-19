---
status: pending
tags: []
subject: Obstetrics
topic: Anatomy Of Female Reproductive Organs
up: 7
---
# The Urinary Bladder
### Anatomy of the Urinary Bladder in Females
The [[urinary bladder]] is a hollow, distensible, spherically shaped pelvic organ when full, which functions as a low-pressure reservoir for storing urine before its expulsion. Because of its intimate structural relationship with the female reproductive tract, it bears major clinical and surgical significance in obstetrics and gynecology.

#### Anatomical Location and Relations
The urinary bladder is situated in the anterior portion of the pelvic cavity. Its specific relationships to surrounding structures are as follows:

| Orientation | Adjacent Structures | Description |
| :--- | :--- | :--- |
| **Anterior** | Pubic symphysis | Separated from the bone by the space of Retzius (prevesical space), which is a fat-filled potential space covered by transversalis fascia. |
| **Posterior** | [[Vagina]] and Cervix | The base of the bladder rests directly adjacent to the anterior vaginal wall. The bladder trigone is located immediately over the middle third of the vagina. |
| **Superior** | [[Uterus]] | The superior surface of the bladder is closely applied to the anterior uterine surface. |
| **Inferior** | [[Pelvic floor]] | The bladder neck and the [[female urethra]] lie anterior to the anterior vaginal wall and pierce the pelvic floor. |

*Mnemonic to remember the anterior-to-posterior arrangement of female pelvic organs:*
**B**efore **V**iewing **U**ltrasound **R**esults 
(**B**ladder $\rightarrow$ **V**agina $\rightarrow$ **U**terus $\rightarrow$ **R**ectum).

#### Structural and Histological Features
*   **Capacity:** The normal urinary bladder can accommodate increasing volumes of urine without a significant rise in internal pressure, typically reaching a maximum normal capacity of at least 300 mL.
*   **Mucosa:** The innermost lining consists of transitional epithelium (urothelium).
*   **Musculature:** The thick, smooth muscle wall of the bladder is referred to as the detrusor muscle.
*   **Bladder trigone:** A clinically significant, smooth triangular region at the internal base of the bladder, defined by the two ureteral orifices superiorly and the internal urethral orifice inferiorly. It sits directly atop the middle third of the vagina.

#### Physiology of Micturition
Bladder storage and emptying require a coordinated interplay between the [[central nervous system]] and local autonomic pathways:
*   **Storage Phase:** The [[Autonomic Nervous System|sympathetic nervous system]] (originating from T11-L2) primarily mediates filling. Stimulation of $\beta$-receptors relaxes the detrusor muscle in the bladder body, while $\alpha$-receptors stimulate contraction of the bladder neck and internal urethral sphincter to maintain continence.
*   **Voiding Phase:** Mediated primarily by the parasympathetic nervous system (S2-S4), which triggers sustained detrusor muscle contraction alongside voluntary relaxation of the pelvic floor and external urethral sphincter. 

#### Surgical and Clinical Significance
The proximity of the urinary bladder to the uterus and vagina makes it highly susceptible to involvement in gynecologic pathology and iatrogenic injury during obstetric and gynecologic procedures.

*   **Surgical Dissection:** In the midline, there is a loose avascular plane that allows the bladder and proximal urethra to be dissected safely away from the lower uterine segment, cervix, and vagina.
*   **Injury Risk:** Susceptibility to bladder injury directly varies with the volume of urine inside it. Therefore, routine bladder catheterization is essential before pelvic surgeries and instrumental deliveries to empty the organ and pull it away from the operative field.
*   **Space of Retzius:** This anatomical space is a crucial surgical landmark and approach for correcting stress urinary incontinence (e.g., Burch colposuspension).
*   **Vesicovaginal fistula:** Unrecognized surgical trauma to the bladder base or bladder trigone during a [[hysterectomy]] or cesarean delivery can result in abnormal communications with the vagina. 
*   **Obstructed Labor:** During prolonged [[obstructed labor]], the bladder becomes an abdominal organ. The bladder base and urethra can get heavily compressed (nipped) between the fetal presenting part and the maternal symphysis pubis. This causes severe ischemia, pressure necrosis, and eventual sloughing of the devitalized tissue, leading to the formation of a genitourinary fistula.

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
