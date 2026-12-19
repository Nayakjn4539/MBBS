---
status: pending
tags: []
subject: Physiology
topic: Sex Differentiation And Development
up: 987
---
# Development of External Genitalia
**Overview of the Bipotential (Indifferent) Stage**
During the early stages of Intrauterine life (up to the 6th or 7th week of gestation), the primordia for the external genitalia are identical in both genetic males and females. This undifferentiated state consists of the following foundational structures:
*   **Genital tubercle**
*   **Urogenital folds** (also known as urethral folds)
*   **Labioscrotal swellings** (also known as genital swellings)
*   **Urogenital sinus**

> [!warning] Diagram Alert
> Flowchart and anatomical sketch illustrating the indifferent stage of external genitalia differentiating into distinct male and female structures under hormonal influence

---

### Male External Genitalia Development (Virilization)
The differentiation of male external genitalia is an active process that is entirely dependent on the presence of [[Androgens]]. 

**Hormonal Control:**
1. The fetal Testis, specifically the **[[Leydig cells]]**, secretes **[[Testosterone]]** under the influence of placental [[Human chorionic gonadotropin]] (hCG).
2. In the target tissues of the external genitalia, the enzyme **5α-reductase** (Type 2) converts Testosterone into its more potent form, **[[Dihydrotestosterone]]** (**DHT**).
3. DHT is the primary active hormone that binds to the intracellular Androgen receptor to stimulate the virilization of the external genitalia.

**Structural Transformations:**
*   **Genital tubercle** elongates rapidly to form the Glans penis and the paired Corpora cavernosa.
*   **Urogenital folds** fuse along the ventral midline to enclose the Penile urethra and form the Corpus spongiosum.
*   **Labioscrotal swellings** enlarge and fuse at the midline to form the Scrotum, which will later receive the descending testes.
*   **Urogenital sinus** differentiates into the [[Prostate gland]] and [[Bulbourethral glands]] (Cowper's glands).

---

### Female External Genitalia Development
Unlike male development, the formation of female external genitalia does not require specific hormonal stimulation by gonadal steroids. It occurs inherently in the **absence of Androgens** (a lack of Testosterone and DHT). This is often termed the "default" or "constitutive" pathway.

**Structural Transformations:**
*   **Genital tubercle** bends inferiorly and remains relatively small to form the highly innervated Clitoris.
*   **Urogenital folds** do not fuse; they remain separate to form the Labia minora.
*   **Labioscrotal swellings** remain unfused, enlarge, and become the fat-filled Labia majora.
*   **Urogenital sinus** remains open, forming the lower two-thirds of the [[Vagina]], the [[Urethra]], and the Greater vestibular glands (Bartholin's glands).

---

### Summary Table: Homologous Structures in Male and Female Genitalia

| Indifferent Embryonic Structure | Male Derivative (Requires DHT) | Female Derivative (Absence of Androgens) |
| :--- | :--- | :--- |
| **Genital tubercle** | Glans penis, Corpora cavernosa | Clitoris |
| **Urogenital folds** | Penile urethra, Corpus spongiosum | Labia minora |
| **Labioscrotal swellings** | Scrotum | Labia majora |
| **Urogenital sinus** | Prostate gland, Bulbourethral glands | Lower Vagina, Paraurethral glands |

---

### Applied Physiology & Clinical Abnormalities

#### 1. 5α-Reductase Deficiency
*   **Pathophysiology:** A genetic mutation causing a lack of the enzyme 5α-reductase, preventing the conversion of Testosterone to DHT in target tissues.
*   **Clinical Presentation:** Patients are genetic males (46, XY) with normal internal genitalia (due to intact Testosterone and [[Mullerian Inhibiting Substance]]) but are born with ambiguous or female-appearing external genitalia.
*   **Penis at 12 Syndrome:** At Puberty, the massive surge of testicular Testosterone can partially overcome the enzyme defect, causing sudden virilization, significant clitoral enlargement (resembling a penis), and deepening of the voice.

#### 2. [[Androgen Insensitivity Syndrome]] ([[Testicular Feminization Syndrome]])
*   **Pathophysiology:** A genetic defect rendering the Androgen receptor completely unresponsive to both Testosterone and DHT.
*   **Clinical Presentation:** Genetic males (46, XY) who develop completely female external genitalia. Because their testes still produce Mullerian Inhibiting Substance, they lack internal female organs (no uterus or fallopian tubes) and present later in life with primary [[Amenorrhea]].

#### 3. [[Congenital Adrenal Hyperplasia]] (CAH)
*   **Pathophysiology:** Most commonly caused by 21β-hydroxylase deficiency, leading to a blockade in cortisol synthesis and a massive compensatory shunting of steroid precursors into the Androgen synthesis pathway.
*   **Clinical Presentation:** High levels of adrenal androgens in a genetic female (46, XX) cause masculinization of the external genitalia at birth (e.g., enlarged clitoris, fused labia), a condition known as **[[Female pseudohermaphroditism]]**.

> **Mnemonic for External Genitalia Derivatives:**
> *Think of the letters!*
> **T**ubercle makes the **T**ip (Glans penis / Clitoris)
> **F**olds make the **F**loor (Ventral Penile urethra / Labia minora)
> **S**wellings make the **S**ac (Scrotum / Labia majora)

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
