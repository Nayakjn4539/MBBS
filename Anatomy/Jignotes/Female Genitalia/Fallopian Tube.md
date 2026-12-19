---
status: pending
tags: []
subject: Anatomy
topic: Female Genitalia
up: 732
---

# Fallopian Tube

The **Fallopian tubes** (also known as uterine tubes, oviducts, or salpinx) are paired, tortuous mucomuscular ducts approximately 10–12 cm in length. They convey the oocyte from the ovary to the uterus, serve as the primary site for [[fertilization]], and transport the developing zygote to the uterine cavity for implantation. 

### Anatomical Parts 
From lateral to medial, the fallopian tube is divided into four structural segments:

| Part | Description & Features |
| :--- | :--- |
| **Infundibulum** | The funnel-shaped, free lateral extremity. It opens into the peritoneal cavity via the *abdominal ostium* (~3 mm diameter). The margins bear numerous finger-like projections called **fimbriae**, which swell and engorge during ovulation to capture the released oocyte. One elongated fimbria, the *ovarian fimbria*, is directly attached to the upper pole of the ovary. |
| **Ampulla** | The widest, longest (~5 cm), and most tortuous part with a thin wall. It possesses a highly folded mucosa and serves as the physiological seat of fertilization. |
| **Isthmus** | The narrow, short (2-3 cm), rounded, and cord-like medial third. Its thick circular muscle coat acts as a functional sphincter to delay the zygote's progress until the uterus is ready for implantation. |
| **Intramural (Interstitial) Part** | The shortest segment (~1 cm) that pierces the myometrium of the uterine wall. It opens into the superior angle of the uterine cavity via the *uterine ostium* (~1 mm diameter). |

> [!warning] Diagram Alert
> Anatomical segments of the fallopian tube illustrating the fimbriated infundibulum, ampulla, isthmus, and intramural portions traversing the uterine wall

### Course and Relations
* The tubes are completely enclosed within the upper free margin of the broad ligament of uterus.
* The specific portion of the broad ligament stretching between the fallopian tube and the attachment of the ovary (mesovarium) is known as the **mesosalpinx**.
* The ampulla intimately arches over the ovary, relating to its anterior and posterior borders, upper pole, and medial surface.

### Blood Supply and Lymphatic Drainage
* **Arterial Supply**: 
  * *Medial two-thirds*: Supplied by the tubal branches of the **uterine artery**.
  * *Lateral one-third*: Supplied by the tubal branches of the **ovarian artery**. 
  * *Note*: These two arterial territories heavily anastomose within the mesosalpinx.
* **Venous Drainage**: Venous blood corresponds to the arterial supply. The lateral portion drains via the pampiniform plexus into the ovarian veins, while the medial portion drains into the uterine venous plexus (ending in internal iliac veins).
* **Lymphatic Drainage**: Lymphatics follow the ovarian vessels ascending to the **lateral aortic (para-aortic) and lumbar lymph nodes**, with a minor contribution draining into the internal iliac nodes.

### Nerve Supply
Innervation is derived from the ovarian and inferior hypogastric autonomic plexuses:
* **Sympathetic**: Fibers from **T10–L1** spinal segments. They regulate the muscular tone and blood vessel constriction.
* **Parasympathetic**: 
  * *Lateral half*: Supplied by the **Vagus nerve**.
  * *Medial half*: Supplied by the **Pelvic splanchnic nerves (S2–S4)**. 
  * *Function*: Parasympathetic input produces vasodilation and inhibits peristalsis.

### Histology (Microanatomy)
The wall of the fallopian tube consists of three distinct layers (notably lacking a submucosa and muscularis mucosae):

1. **Mucosa**: 
   * Highly folded into primary, secondary, and tertiary longitudinal folds, which are most complex and numerous in the ampulla. 
   * **Lining Epithelium**: Simple ciliated columnar epithelium resting on a highly cellular and vascular lamina propria. It contains two functionally distinct cell types:
     * *Ciliated columnar cells*: More prominent during the proliferative phase; their cilia beat towards the uterus to propel the ovum/zygote.
     * *Nonciliated columnar cells (Peg cells)*: Taller secretory cells that provide a nutrient-rich fluid to nourish the gametes and facilitate sperm capacitation.
2. **Muscularis Externa**: 
   * Formed of smooth muscle arranged in an **inner circular** (thickest in the isthmus) and an **outer thin longitudinal** layer. 
   * Responsible for peristaltic contractions that aid in gamete propulsion.
3. **Serosa**: 
   * The outermost coat formed by the visceral peritoneum (mesothelium) and underlying supportive connective tissue.

> [!warning] Diagram Alert
> Histological cross-section of the fallopian tube highlighting the intricately folded mucosa lined by ciliated and peg cells, surrounded by the muscularis and serosa

### Embryological Development
* The fallopian tubes develop from the unfused cranial portions of the paired paramesonephric duct (Müllerian ducts). 
* The original cranial coelomic invagination remains open as the abdominal ostium (pelvic opening) of the tube.

### Applied Anatomy (Clinical Correlates)
* **Tubal/Ectopic Pregnancy**: If the fertilized ovum fails to traverse the tube and implants within its mucosal lining (most commonly in the ampulla), an [[ectopic pregnancy]] occurs. The thin-walled tube cannot accommodate the growing embryo, frequently leading to life-threatening tubal rupture and hemorrhage.
* **Salpingitis**: Inflammation of the fallopian tube, commonly due to pelvic inflammatory disease (PID). It can result in mucosal adhesion, scarring, and tubal obstruction, acting as a leading cause of female infertility.
* **Tubal Patency Testing**: Evaluated clinically via **Hysterosalpingography (HSG)** (radiopaque dye injected through the cervix visualizes the uterine cavity and spill of contrast into the peritoneal cavity) or by laparoscopy.
* **Tubectomy (Tubal Ligation)**: A highly effective method of permanent female contraception where a segment of the fallopian tubes is resected, ligated, or mechanically blocked (via clips or rings) to prevent sperm from reaching the oocyte.

**Mnemonic for the parts of the Fallopian Tube (Lateral to Medial):**
**I** **A**m **I**n **I**nterstitial
* **I**nfundibulum
* **A**mpulla
* **I**sthmus
* **I**ntramural (Interstitial)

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
