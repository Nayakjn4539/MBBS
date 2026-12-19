---
status: pending
tags: []
subject: Obstetrics
topic: Anatomy Of Female Reproductive Organs
up: 8
---

# Ureter

### Overview of the Pelvic Ureter

The ureter is a retroperitoneal fibromuscular tube that transports urine from the renal pelvis to the [[urinary bladder]]. In females, the anatomy, course, and relations of the pelvic ureter are of paramount importance due to its close proximity to the female internal genital organs and its high susceptibility to iatrogenic injury during major gynecological surgeries like a [[hysterectomy]].

**Key Dimensions**
*   **Length in the pelvis:** Approximately 13 cm.
*   **Diameter:** Approximately 5 mm.

---

### Course and Relations of the Pelvic Ureter

The course of the pelvic ureter can be divided into several anatomically critical segments as it descends into the pelvic cavity and ultimately enters the urinary bladder.

#### 1. Entry into the Pelvis (At the Pelvic Brim)
*   The ureter enters the true pelvis by crossing anterior to the bifurcation of the common iliac artery, lying over the sacroiliac joint.
*   **Right Side:** Lies behind the root of the mesentery.
*   **Left Side:** Lies behind the apex of the mesosigmoid.

#### 2. Descent along the Lateral Pelvic Wall
*   It courses downwards in direct contact with the peritoneum.
*   Lies anterior to the internal iliac artery and immediately behind the ovary, forming the posterior boundary of the ovarian fossa.
*   It courses medial to the ovarian vessels (which cross over the ureter near the pelvic brim to supply the [[ovaries]]).

#### 3. Course across the Pelvic Floor
*   Upon reaching the level of the ischial spine, it runs forwards and medially across the [[pelvic floor]] along the base of the broad ligament.
*   It lies in relation to the lateral vaginal fornix.

#### 4. The Ureteric Tunnel and Uterine Artery Crossing
*   It enters the ureteric canal within the condensations of the cardinal ligament (Mackenrodt’s ligament).
*   At this level, it is crossed **anteriorly** by the uterine artery. 
*   It is situated very close to the supravaginal cervix, approximately 1.5 cm to 2 cm lateral to the internal os. At this location, the vaginal artery lies below it.

#### 5. Insertion into the Bladder
*   After traversing a short distance on the anterior vaginal fornix, it courses obliquely into the wall of the urinary bladder for about 2 cm.
*   It pierces the lateral angle of the urinary bladder and opens into the base of the trigone.

> [!warning] Diagram Alert
> anatomical course and relations of the pelvic ureter including the crossing of the uterine artery

---

### Histological Structure

The wall of the ureter is composed of three distinct layers:
1.  **Mucous Membrane:** Lined by a stratified transitional epithelium (urothelium).
2.  **Muscle Coat (Muscularis):** Contains smooth muscle fibers arranged in an inner longitudinal layer and an outer circular layer.
3.  **Outer Sheath:** A protective connective tissue sheath (adventitia) that is firmly adherent to the overlying peritoneum.

---

### Blood Supply, Lymphatics, and Innervation

| Feature | Description |
| :--- | :--- |
| **Arterial Supply** | Variable and highly anastomotic. Derived from branches of the renal artery, ovarian artery, common iliac artery, internal iliac artery, uterine artery, and vesical arteries. In the pelvis, blood vessels predominantly enter the ureter from its lateral aspect. |
| **Venous Drainage** | Venous channels correspond to the arterial supply and drain into the internal iliac veins and ovarian veins. |
| **Innervation** | Derived from the ovarian plexus and the vesical plexus. |

---

### Areas of Anatomical Constriction

The pelvic ureter features specific anatomical constrictions where ureteric calculi (stones) are most prone to becoming impacted:
1.  Where it crosses the pelvic brim over the iliac vessels.
2.  Where it is crossed by the uterine artery within the broad ligament.
3.  In the intravesical part (as it obliquely traverses the bladder wall).

---

### Clinical and Surgical Anatomy

The ureter is exceptionally vulnerable to iatrogenic injury during gynecological procedures such as a hysterectomy (both abdominal and vaginal) and pelvic lymph node dissections. 

#### Sites of High Susceptibility to Ureteral Injury:
1.  **At the Pelvic Brim:** Near the infundibulopelvic ligament where it crosses the iliac vessels. It can be accidentally ligated when clamping the ovarian vessels.
2.  **At the Internal Os:** Where it is crossed anteriorly by the uterine artery ("water under the bridge"). This is the **most common site of ureteric injury** during a hysterectomy.
3.  **Within the Broad Ligament:** During dissection or clamping of the cardinal ligament.
4.  **At the Vaginal Vault:** Near the anterior vaginal wall where the ureter enters the bladder; highly susceptible during clamping of the vaginal angles. 

#### Surgical Safeguards:
*   **Identification:** The best way to definitively identify the ureter in the surgical field is by visualizing the characteristic [[peristalsis]] of the ureteric musculature.
*   **Devascularization Risk:** Because the pelvic ureter receives its blood supply from the lateral aspect, aggressive skeletonization and stripping of its adventitia can result in devascularization, leading to ischemic necrosis and subsequent [[Urinary tract fistulae#Ureterovaginal Fistula|ureterovaginal fistula]] formation. 

> **Mnemonic for Ureter and Uterine Artery Relation:**
> *“Water under the bridge”* 
> * Water = Urine (flowing within the ureter)
> * Bridge = Uterine artery (crossing over the ureter anteriorly).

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
