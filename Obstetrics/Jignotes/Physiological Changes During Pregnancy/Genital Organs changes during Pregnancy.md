---
status: pending
tags: []
subject: Obstetrics
topic: Physiological Changes During Pregnancy
up: 31
---

# Genital Organs changes during Pregnancy

### Physiological Changes in Genital Organs During Pregnancy

During a normal pregnancy, the female reproductive tract undergoes profound anatomical, physiological, and biochemical adaptations to accommodate the growing [[Human Chorionic Gonadotropin|fetus]], placenta, and [[amniotic fluid]]. These changes are primarily mediated by hormonal stimuli.

> [!warning] Diagram Alert
> structural changes in the female reproductive organs comparing a non-pregnant state to a full-term pregnancy

#### 1. Changes in the [[Uterus]]
The uterus undergoes massive growth and transformation from a small, almost solid organ to a large, thin-walled muscular sac.

*   **Weight:** Increases from approximately 70 g in the non-pregnant state to nearly 1100 g at term.
*   **Capacity:** Total volume increases from 10 mL or less to an average of 5 L (and in some cases, up to 20 L). This represents a 500- to 1000-fold increase in capacity.
*   **Shape:** Changes from a piriform (pear) shape to a more globular shape in the first trimester, eventually becoming ovoid as pregnancy advances.
*   **Musculature:** The enlargement is primarily due to marked [[hypertrophy]] of existing smooth muscle cells rather than the addition of new cells, alongside an accumulation of fibrous tissue and elastic tissue. 
*   **Orientation:** Uterus undergoes dextro rotation. As the uterus rises out of the pelvic cavity into the abdomen, it meets resistance from left-sided structures like colon and naturally shifts into the available space on the right.
*   **Hegar's sign:** A clinical sign elicited during the first trimester. It is the palpable softening of the lower uterine segment, making the firm uterine fundus and the firm cervix feel as if they are two separate structures.

| Parameter | Non-Pregnant State | Full-Term Pregnancy |
| :--- | :--- | :--- |
| **Weight** | ~ 70 g | ~ 1100 g |
| **Capacity** | ≤ 10 mL | 5 L to 20 L |
| **Shape** | Piriform | Globular, then Ovoid |
| **Consistency** | Firm, solid | Thin-walled, cystic/muscular |

#### 2. Changes in the Cervix
The cervix acts as a barrier to infection and functionally retains the pregnancy until the onset of labor.

*   **Goodell's sign:** Marked softening of the cervix due to increased vascularity, edema, and cellular hypertrophy.
*   **Chadwick's sign:** A bluish or violet discoloration of the cervix (and [[vagina]]) resulting from marked hyperemia and increased vascularity.
*   **Glandular Proliferation:** The endocervical glands undergo significant hypertrophy and hyperplasia. By the end of pregnancy, these glands occupy up to 50% of the entire cervical mass.
*   **Cervical Ectropion (Eversion):** Proliferating columnar epithelium extends outward onto the vaginal portion of the cervix (ectocervix). This velvety red tissue is highly vascular and may bleed easily, especially upon contact during a Pap smear.
*   **Mucus Plug Formation:** The endocervical mucosal cells secrete copious, tenacious mucus that seals the cervical canal. This plug provides a critical immunological barrier protecting the uterine contents. At the onset of labor, it is expelled along with slight bleeding, referred to as the **bloody show**.
*   **Microscopic Changes:**
    *   *Mucus Crystallization:* Due to high levels of [[progesterone]], dried cervical mucus shows a "beading" pattern rather than the typical "ferning" pattern (ferning during pregnancy suggests amniotic fluid leakage).
    *   **Arias-Stella reaction:** An exaggerated hypersecretory appearance and glandular hyperplasia. These marked cellular changes can sometimes mimic atypical glandular cells on cytology, making cervical screening interpretations challenging.

#### 3. Changes in the Vagina and [[Perineum]]
The vagina and perineal structures prepare for the massive distention required during delivery.

*   **Vascularity:** Pronounced hyperemia and increased blood flow lead to the characteristic violet color (**Chadwick's sign**). 
*   **Structural Alterations:** 
    *   Significant increase in mucosal thickness.
    *   Loosening of the underlying connective tissue.
    *   Hypertrophy of smooth muscle cells.
*   **Papillary Changes:** The papillae of the vaginal epithelium undergo extreme hypertrophy, resulting in a finely bumpy, "hobnailed" appearance.
*   **Secretions:** Vaginal discharge significantly increases. This condition, known as physiological leukorrhea, consists of thick, white, acidic secretions (protective against ascending infections).
*   **Glandular Cysts:** Small (up to 1 cm) Bartholin gland duct cysts are common during pregnancy due to altered glandular secretions and minor blockages.

#### 4. Changes in the [[Fallopian Tubes]]
While the changes here are less dramatic than in the uterus, the fallopian tubes adapt to the pregnant state.

*   **Musculature:** The muscular layer of the tubes undergoes very little hypertrophy.
*   **Epithelium:** The ciliated tubal mucosa (endosalpinx) becomes somewhat flattened.
*   **Stroma:** Decidual cells may develop within the stroma of the endosalpinx, though they do not form a continuous decidual membrane.

#### 5. Changes in the [[Ovaries]]
The ovaries temporarily suspend ovulation during pregnancy and undergo functional shifts.

*   **[[Corpus Luteum]] of Pregnancy:** Sustains the early pregnancy by secreting progesterone until the placenta takes over this role completely (around 10-12 weeks).
*   **Theca-Lutein Cysts (Hyperreactio luteinalis):**
    *   Benign cystic lesions resulting from exaggerated physiological follicle stimulation by high levels of human chorionic gonadotropin (hCG).
    *   Usually bilateral and can become massively enlarged.
    *   Frequently associated with [[gestational trophoblastic disease]] (like [[hydatidiform mole]]), multiple gestations, or [[Diabetes Mellitus|diabetes]]. 
    *   Generally asymptomatic, but can occasionally undergo hemorrhage causing abdominal pain, or result in temporary maternal virilization (hirsutism, clitoromegaly) due to elevated [[testosterone]] and [[androstenedione]]. They are self-limiting and resolve postpartum.

---
### Mnemonic

To remember the three classic early clinical signs found in the genital organs: 
**"HCG"** makes the organs change!
*   **H**egar's sign = **H**alfway (Softening of the *lower* uterine segment, halfway between fundus and cervix).
*   **C**hadwick's sign = **C**olor (Bluish/violet discoloration of the cervix and vagina).
*   **G**oodell's sign = **G**ooey (Softening of the cervix).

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
