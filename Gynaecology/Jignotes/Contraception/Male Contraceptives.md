---
status: pending
tags: []
subject: Gynaecology
topic: Contraception
up: 169
---

# Male Contraceptives

### Male Contraception

Male contraception methods are currently limited compared to female options, primarily categorized into behavioral, barrier, and surgical methods. Research is ongoing for hormonal and non-hormonal pharmacological approaches.

#### 1. Behavioral Methods

**[[Coitus Interruptus]] (Withdrawal Method)**
*   **Mechanism:** Withdrawal of the penis from the [[vagina]] before [[ejaculation]] to prevent semen deposition.
*   **Efficacy:** High failure rate (Typical use failure: ~20-22%).
*   **Drawbacks:**
    *   Requires high motivation and self-control.
    *   Pre-ejaculatory fluid may contain sperm.
    *   Does not protect against sexually transmitted infections (STIs).

---

#### 2. Barrier Methods

**Male Condom**
*   **Description:** A sheath worn over the erect penis.
*   **Materials:**
    *   **Latex:** Most common; provides protection against STIs and [[human immunodeficiency virus]] (HIV).
    *   **Polyurethane/Synthetic:** For latex-allergic patients; conducts heat better but has higher breakage rates.
    *   **Natural Membrane (Lamb cecum):** Effective for contraception but porous to viruses (no HIV/STI protection).
*   **Mechanism:** Physical barrier preventing spermatozoa from entering the female reproductive tract.
*   **Efficacy:**
    *   Perfect use failure rate: ~2%.
    *   Typical use failure rate: ~15–18% (due to inconsistent use, slippage, or breakage).
*   **Advantages:**
    *   Cheap, accessible, no prescription needed.
    *   Only reversible male method currently available (besides withdrawal).
    *   Significant protection against STIs (Gonorrhea, Syphilis, HIV, Chlamydia).
*   **Disadvantages:**
    *   Interruption of sexual activity.
    *   Decreased sensation.
    *   Risk of slippage or rupture.

> [!warning] Diagram Alert
> Correct application of a male condom showing the reservoir tip to collect semen and unrolling to the base of the penis

---

#### 3. Surgical Methods (Permanent)

**[[Vasectomy]]**
*   **Definition:** Surgical interruption of the vas deferens to prevent the passage of sperm into the ejaculate.
*   **Types:**
    1.  **Conventional Vasectomy:** Incision made in the scrotum to access the vas.
    2.  **No-Scalpel Vasectomy (NSV):** The standard of care in many national programs.
        *   Developed by Dr. Li Shunqiang in China.
        *   Uses specific instruments: **Ringed clamp** (to fix the vas) and **Dissecting forceps** (to puncture skin and spread tissue).
        *   **Advantages of NSV:** Less bleeding, lower infection rate, smaller wound, faster recovery compared to conventional methods.

**Steps of Vasectomy (NSV Technique)**
1.  **Identification:** The vas deferens is palpated and fixed subcutaneously using the ring clamp (three-finger technique).
2.  **Anesthesia:** Local anesthesia (Lignocaine) injected into the skin and perivasal sheath.
3.  **Access:** Skin punctured with dissecting forceps; the vas is elevated and stripped of its sheath.
4.  **Occlusion:**
    *   A segment of the vas is excised (optional but common).
    *   Ends are ligated (suture) or cauterized (diathermy).
    *   **Fascial Interposition:** Placing a layer of fascia between cut ends significantly reduces failure rates (recanalization).
5.  **Completion:** The vas is returned to the scrotum; no skin sutures are usually needed for the puncture wound.

**Post-Vasectomy Counseling (Crucial for Exams)**
*   **Immediate Sterility:** Vasectomy does **NOT** produce immediate sterility. Sperm remain stored in the [[seminal vesicles]] and distal vas.
*   **Contraception:** Couples must use backup contraception.
*   **Clearance:**
    *   A [[semen analysis]] is required to confirm azoospermia.
    *   Timing: Usually **3 months** post-procedure or after **15–20 ejaculations**.
    *   Two consecutive sperm-free samples are ideal for confirmation.

**Complications**
*   **Early:**
    *   Scrotal hematoma (most common complication).
    *   Wound infection (rare with NSV).
    *   Epididymitis.
*   **Late:**
    *   **Sperm Granuloma:** Inflammatory nodule at the cut end of the vas due to sperm leakage; can be painful.
    *   **Chronic Scrotal Pain:** Post-vasectomy pain syndrome.
    *   **Antibody Formation:** 50–70% of men develop **anti-sperm antibodies**, which may complicate future fertility if reversal is attempted.
    *   *Note:* Studies confirm **no association** between vasectomy and prostate cancer or cardiovascular disease.

**Reversibility**
*   Procedure: Vasovasostomy or vasoepididymostomy (microsurgical techniques).
*   Success: Patency rates are high (~90%), but pregnancy rates are lower (~50%) due to anti-sperm antibodies and duration since vasectomy.

| Feature | Conventional Vasectomy | No-Scalpel Vasectomy (NSV) |
| :--- | :--- | :--- |
| **Incision** | Scalpel incision (1-2 cm) | Puncture (no incision) |
| **Instruments** | Standard surgical set | Ring clamp & Dissecting forceps |
| **Sutures** | Skin sutures required | No skin sutures |
| **Complications** | Higher hematoma/infection rate | Minimal hematoma/infection |
| **Recovery** | Slower | Faster |

---

#### 4. Novel and Investigational Methods

**Hormonal Contraception (Male)**
*   **Principle:** Suppression of [[gonadotropins]] (FSH/LH) to inhibit [[spermatogenesis]] (azoospermia) while maintaining androgenic effects for libido/potency.
*   **Agents:**
    *   **[[Testosterone]] Enanthate:** Injections to suppress pituitary gonadotropins.
    *   **Progestin + Androgen:** Combination to suppress sperm production while replacing testosterone.
*   **Status:** Mostly in clinical trial phases; not widely commercially available.

**Non-Hormonal Methods (Investigational)**
*   **RISUG (Reversible Inhibition of Sperm Under Guidance):**
    *   Injection of a polymer (styrene maleic anhydride) into the vas deferens.
    *   Causes physical blockage and chemical disruption of the sperm membrane.
    *   Currently in advanced clinical trials in India.
*   **Immunocontraception:** Vaccines targeting FSH or GnRH (experimental).

---

### Mnemonics

**Protocol for Vasectomy Follow-up: "The Rule of 3"**
*   **3** months wait.
*   Use backup contraception.
*   **3**0 million sperm? No, aim for **0** (Azoospermia).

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
