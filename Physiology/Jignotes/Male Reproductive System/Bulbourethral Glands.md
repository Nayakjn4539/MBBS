---
status: pending
tags: []
subject: Physiology
topic: Male Reproductive System
up: 1012
---

# Bulbourethral Glands

### Bulbourethral Glands (Cowper's Glands)

#### Anatomical Location and Structure
*   The **bulbourethral glands**, also known as **Cowper's glands**, are small, pea-sized [[Functional Anatomy of Male Reproductive Tract#Accessory Sex Glands|accessory sex glands]] located near the base of the penis.
*   Their ducts empty directly into the penile urethra. 
*   These glands contribute approximately **10%** of the total semen volume.

> [!warning] Diagram Alert
> anatomical location of the bulbourethral glands in relation to the prostate, seminal vesicles, and penile urethra

#### Secretion Characteristics and Composition
The secretions from the bulbourethral glands are primarily released during sexual excitement, occurring *before* the main phases of [[emission]] and [[ejaculation]]. This pre-ejaculatory fluid is uniquely composed to prepare the reproductive tract for the passage of spermatozoa.

| Secretion Component | Characteristic / Physiologic Role |
| :--- | :--- |
| **Alkaline fluid** | Buffers and neutralizes the acidic environment of the [[urethra]] (caused by residual urine), protecting the passing sperm. |
| **Mucus** | Highly mucoid in nature; acts as a primary **lubricant** for the urethra and the glans penis during coitus. |
| **Hyaluronidase** | An [[Enzyme\|enzyme]] that facilitates the penetrability of spermatozoa through the layers surrounding the ovum (specifically breaking down hyaluronic acid) in the female reproductive tract. |

#### Physiological Functions
1. **Cleansing and Buffering:** The male urethra is a shared pathway for both the urinary system and the reproductive system. The **alkaline nature** of the Cowper's gland secretion actively cleanses the urethral tract of acidic urine residue, ensuring a safe, non-toxic passageway for the highly sensitive sperm.
2. **Lubrication:** The copious mucus provides essential lubrication that reduces friction within the urethra and aids in the physical act of copulation.
3. **Fertilization Assistance:** The presence of hyaluronidase actively assists the sperm in penetrating the granulosa cell mass and the zona pellucida of the ovum after reaching the fallopian tube.

#### Regulation
*   The secretion of the bulbourethral glands is primarily under the control of the **parasympathetic nervous system**.
*   Sexual stimulation triggers the release of this mucoid fluid prior to the sympathetic-driven processes of emission and ejaculation.

> **Mnemonic for Bulbourethral (Cowper's) Gland Function:**
> Remember **MAC** for what Cowper's fluid is:
> **M** - **M**ucus (lubricates)
> **A** - **A**lkaline (buffers acidic urine)
> **C** - **C**leanses the urethra before ejaculation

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
