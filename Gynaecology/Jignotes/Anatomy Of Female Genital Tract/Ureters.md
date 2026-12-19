---
status: pending
tags: []
subject: Gynaecology
topic: Anatomy Of Female Genital Tract
up: 9
---
# Ureters

### Anatomy of the Female Pelvic Ureter

The [[ureter]] is a pair of thick-walled, narrow, muscular tubes that convey urine from the kidneys to the [[urinary bladder]]. In obstetrics and gynecology, a thorough knowledge of the ureteric course is critical due to its close proximity to the female reproductive organs and the high risk of iatrogenic injury during pelvic surgeries.

#### General Features and Dimensions
*   **Nature:** It is a retroperitoneal structure.
*   **Length:** Approximately 25–30 cm (10–12 inches).
*   **Diameter:** About 3–5 mm (though the lumen is narrower).
*   **Parts:**
    1.  **Abdominal Part:** Extends from the renal pelvis to the pelvic brim.
    2.  **Pelvic Part:** Extends from the pelvic brim to the bladder (approx. 13 cm in length).

> [!warning] Diagram Alert
> Course of the ureter in the female pelvis showing relations to the ovary, broad ligament, and uterine artery

---

#### Course and Relations of the Pelvic Ureter

The pelvic course of the ureter is of primary concern to the gynecologist. It can be divided into distinct segments based on its path:

**1. Entry into the Pelvis (The Pelvic Brim)**
*   The ureter enters the pelvis by crossing *in front* of the bifurcation of the common iliac artery.
*   **Landmark:** It crosses over the sacroiliac joint.
*   **Side differences:**
    *   **Right side:** Behind the root of the mesentery.
    *   **Left side:** Behind the apex of the sigmoid mesocolon.
*   **Relation to Ovarian Vessels:** At the pelvic brim, the ureter lies just **medial** to the ovarian vessels contained within the infundibulopelvic ligament (suspensory ligament of the ovary).

**2. The Downward Course (Lateral Pelvic Wall)**
*   After crossing the brim, it runs downwards and backwards in contact with the peritoneum.
*   **Posterior Boundary of Ovarian Fossa:** It lies anterior to the internal iliac artery and forms the posterior boundary of the ovarian fossa (the depression where the ovary lies).
*   **Obturator Nerve:** It runs close to the obturator nerve and vessels laterally.

**3. The Inward Course (Pelvic Floor)**
*   Upon reaching the level of the ischial spine, the ureter turns forwards and medially.
*   It travels along the base of the broad ligament.
*   **Uterine Artery Crossing ("Water Under the Bridge"):** As the ureter courses medially towards the uterus, it is crossed *anteriorly* by the uterine artery (from lateral to medial).
    *   This crossing occurs approximately **1.5 to 2 cm** lateral to the cervix (at the level of the internal os).
*   **Ureteric Tunnel:** It passes through a condensation of endopelvic fascia within the cardinal ligament (Mackenrodt's ligament) known as the ureteric tunnel.

**4. Entry into the Bladder (Intravesical Part)**
*   After passing the cervix, it traverses a short distance alongside the anterior vaginal fornix.
*   It pierces the lateral angle of the urinary bladder.
*   **Oblique Course:** It runs obliquely through the bladder wall for about **2 cm** before opening at the lateral angle of the trigone. This oblique tunnel acts as a valve to prevent vesicoureteral reflux.

---

#### Constrictions of the Ureter
The ureter is not of uniform caliber; it presents three physiological narrowings (constrictions) relevant for the impaction of ureteric stones (calculi):
1.  **Pelvic Brim:** Where it crosses the common iliac artery.
2.  **Ischial Spine:** Where it is crossed by the uterine artery.
3.  **Ureterovesical Junction:** The narrowest part as it pierces the bladder wall.

---

#### Blood Supply and Innervation
The ureter receives a segmental blood supply from arteries along its course. These vessels anastomose in the adventitial sheath (a protective connective tissue sheath).

| Segment of Ureter | Arterial Supply (Branches from) | Venous Drainage |
| :--- | :--- | :--- |
| **Abdominal/Upper** | Renal artery, Gonadal (Ovarian) artery | Renal/Gonadal veins |
| **Pelvic/Middle** | Common iliac artery, Internal iliac artery | Internal iliac vein |
| **Distal/Terminal** | Uterine artery, Superior/Inferior vesical arteries, Vaginal artery | Vesical venous plexus |

*   **Nerve Supply:** Derived from the renal, aortic, superior, and inferior hypogastric plexuses (T10 to L1 for sensory; S2–S4 for parasympathetic).
    *   *Clinical Relevance:* Ureteric colic (pain) is referred to the dermatomes T10–L2 (loin to groin).

> **Note:** Stripping the ureter of its adventitial sheath during surgery can compromise its blood supply, leading to ischemic necrosis and fistula formation.

---

#### Surgical Importance and Sites of Injury
The ureter is the structure most susceptible to injury during gynecological surgeries (hysterectomy, oophorectomy).

**Common Sites of Injury:**

1.  **At the Pelvic Brim (Infundibulopelvic Ligament):**
    *   **Risk:** During oophorectomy or ligation of ovarian vessels.
    *   **Reason:** The ureter lies immediately medial to the ovarian vessels.
    *   **Prevention:** The peritoneum must be opened and the ureter identified before clamping the ovarian pedicle.

2.  **Near the Cervix (Crossing of Uterine Artery):**
    *   **Risk:** During [[hysterectomy]] while clamping the uterine artery.
    *   **Reason:** The ureter passes *under* the uterine artery ("Water under the bridge") about 1.5 cm lateral to the cervix.
    *   **Prevention:** Clamp the uterine artery close to the uterus; mobilize the bladder downwards.

3.  **At the Vaginal Vault (Cardinal Ligament):**
    *   **Risk:** During excessive lateral clamping of the vaginal vault or during reperitonealization.
    *   **Reason:** The ureter runs close to the lateral vaginal fornix.
    *   **Prevention:** Incorporate vaginal mucosa carefully; avoid deep lateral bites.

4.  **During Repair of Ovarian Fossa Bleeding:**
    *   Blind clamping in the ovarian fossa to stop hemorrhage can crush the ureter, which forms the posterior boundary of the fossa.

**Mnemonic for Relation:**
> **"Water under the Bridge"**
> *   **Water:** Urine in the Ureter
> *   **Bridge:** The Uterine Artery
> *   *Interpretation:* The Ureter passes *posterior* (under) to the Uterine Artery.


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
