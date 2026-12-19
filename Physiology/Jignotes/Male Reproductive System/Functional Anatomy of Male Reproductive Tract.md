---
status: pending
tags: []
subject: Physiology
topic: Male Reproductive System
up: 1002
---

# Functional Anatomy of Male Reproductive Tract

The male reproductive system is specialized to manufacture healthy spermatozoa capable of fertilizing an ovum, and to secrete sex hormones (primarily [[androgens]] such as [[testosterone]]). Unlike the female reproductive system, male gamete production is a continuous phenomenon following puberty.

> [!warning] Diagram Alert
> Sagittal section of the male reproductive system displaying the testes, epididymis, vas deferens, accessory glands (prostate, seminal vesicles), and penis

#### The Testes (Male Gonads)
The testes are the primary reproductive organs, housed bilaterally outside the abdominal cavity within the scrotum. 
*   **Temperature Regulation:** Normal [[spermatogenesis]] requires an optimal temperature of approximately 32°C, which is significantly cooler than the core body temperature. This is facilitated by evaporative cooling in the scrotum and a counter-current heat exchange mechanism between the spermatic arteries and the pampiniform plexus of veins.
*   **Seminiferous Tubules:** Up to 900 highly convoluted tubes (each averaging over 0.5 meters in length) where spermatogenesis takes place.
    *   **[[Sertoli cells]] (Nurse Cells):** Large, complex columnar cells extending from the basal lamina to the tubule lumen. They nourish developing spermatozoa, phagocytose residual cytoplasm, and secrete androgen-binding protein (ABP), [[inhibin]], and [[Mullerian inhibiting substance]] (MIS).
    *   **[[Blood-Testis Barrier]]:** Formed by tight junctions between adjacent Sertoli cells near the basal lamina. It protects developing germ cells from blood-borne noxious agents and prevents the body's immune system from generating an autoimmune response against highly antigenic sperm.
*   **Interstitial Tissue:** Located in the spaces between the seminiferous tubules. It contains the [[Leydig cells]] (interstitial cells), which are rich in mitochondria and endoplasmic reticulum and synthesize testosterone under the influence of [[luteinizing hormone]] (LH).

#### The Duct System
The ductal pathway safely transports and matures spermatozoa from the testes to the exterior environment.
*   **Rete Testis & Efferent Ductules:** Sperm formed in the seminiferous tubules drain into a network of ducts called the rete testis and subsequently into the head of the epididymis.
*   **Epididymis:** A highly coiled tube, approximately 6 meters long, where sperm undergo critical maturation.
    *   The secretory epithelium adds components that grant sperm forward motility and fertilizing capability.
    *   Sperm undergo **decapacitation** here, wherein surface membrane changes prevent the acrosome reaction prior to contacting an egg.
*   **Vas Deferens (Ductus Deferens):** A thick-walled muscular tube with rich sympathetic innervation. It transports sperm from the tail of the epididymis to the ejaculatory duct. It enlarges terminally to form the ampulla of the vas deferens. Bursts of sympathetic stimulation cause peristaltic contractions during [[emission]] and [[ejaculation]].
*   **Ejaculatory Ducts:** Formed by the union of the vas deferens and the duct of the [[seminal vesicle]], emptying into the prostatic urethra.

> **Mnemonic for the Pathway of Sperm:** 
> **SEVEN UP**
> **S**eminiferous tubules ➔ **E**pididymis ➔ **V**as deferens ➔ **E**jaculatory duct ➔ (**N**othing) ➔ **U**rethra ➔ **P**enis.

#### Accessory Sex Glands
These glands contribute to the composition of semen (or [[seminal fluid]]), which provides nourishment, lubrication, and a buffering medium for sperm.

| Accessory Gland | Contribution to Semen Volume | Key Secretory Components & Functions |
| :--- | :--- | :--- |
| **[[Seminal Vesicles]]** | ~60% | Secrete a mucoid, alkaline fluid rich in **[[fructose]]** (vital nutrient for sperm), **[[prostaglandins]]** (cause uterine contractions to propel sperm during coitus), and **[[fibrinogen]]** or semenogelins (causes semen coagulation post-ejaculation). |
| **[[Prostate Gland]]** | ~20-30% | Secretes a thin, milky, slightly alkaline fluid containing **[[citrate]]**, **zinc**, **[[spermine]]**, and **[[acid phosphatase]]**. Also secretes **prostate-specific antigen (PSA)** (fibrinolysin), which liquefies coagulated semen 10-15 minutes after ejaculation to facilitate sperm motility. |
| **[[Bulbourethral Glands]]** (Cowper's Glands) | ~10% | Small, pea-sized glands secreting a clear, alkaline mucoid fluid that serves as a lubricant and buffers the acidic [[urethra]] before emission and ejaculation. |

#### The External Genitalia
*   **Scrotum:** A sac-like cutaneous structure containing the testes, crucial for maintaining the optimal temperature gradient necessary for spermatogenesis.
*   **Penis:** The male intromittent organ essential for internal insemination during coitus.
    *   **Erectile Tissue:** It comprises two dorsolateral **corpora cavernosa** and one ventral **corpus spongiosum** (which safely encloses the penile urethra).
    *   [[Erection]] is a complex neurovascular event mediated by parasympathetic nerves (nervi erigentes) that release [[nitric oxide]] (NO) and vasoactive intestinal polypeptide (VIP), leading to profound vasodilation of the penile arteries and engorgement of the cavernous spaces.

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
