---
status: pending
tags: []
subject: Anatomy
topic: Male Genitalia
up: 719
---

# Corpora Cavernosa

## Anatomical Location and Structure
The corpora cavernosa (singular: *corpus cavernosum*) are paired, elongated dorsal masses of erectile tissue that make up the primary erectile volume of the penis. They lie in intimate apposition with one another along the length of the penile body.

*   **Root (Proximal part):** In the superficial perineal pouch, the posterior extensions of the corpora cavernosa diverge to form the two crura of the penis. Each crus is firmly attached to the margins of the pubic arch (ischiopubic rami) and is covered by the [[Ischiocavernosus]] muscle.
*   **Body (Middle part):** The two masses run forward side by side, forming the dorsal and lateral aspects of the body of the penis.
*   **Distal Termination:** The corpora cavernosa do not reach the very end of the penis. They terminate distally under the cover of the glans penis as blunt, rounded, conical extremities. 

## Fascial Coverings and Septum
*   **[[Tunica albuginea]]:** A dense, highly specialized fibroelastic envelope that tightly surrounds the corpora cavernosa. It consists of two layers:
    1.  *Outer longitudinal layer:* Encircles both corpora as a single unit.
    2.  *Inner circular layer:* Surrounds each corpus separately. 
*   **Pectiniform Septum:** The deep circular fibers of the tunica albuginea meet in the midline to form a median septum. This septum is thick and complete proximally but becomes incomplete and comb-like (pectiniform) distally. This allows for free communication and exchange of blood flow between the right and left cavernous bodies.
*   **Buck's Fascia (Deep Fascia of the Penis):** A dense fascial sheath external to the tunica albuginea that robustly envelops both corpora cavernosa and then splits to enclose the ventral corpus spongiosum.

## Microstructure of Erectile Tissue
The interior of the corpora cavernosa has a sponge-like appearance due to a complex network of blood-filled spaces:
*   **Cavernous Spaces (Sinuses):** Interconnected, endothelium-lined spaces that are larger in the center of the corpora and smaller towards the periphery.
*   **Trabeculae:** The cavernous spaces are separated by trabeculae composed of smooth muscle bundles, elastic fibers, collagen, and loose areolar connective tissue.

## Blood Supply and Venous Drainage
The vascular architecture of the corpora cavernosa is highly specialized to facilitate the mechanism of erection.
*   **Arterial Supply:** 
    *   The primary blood supply comes from the Deep artery of the penis (a branch of the internal pudendal artery), which pierces the tunica albuginea proximally and runs near the center of each corpus cavernosum.
    *   It gives off straight arteries and coiled, specialized Helicine arteries that open directly into the cavernous spaces.
*   **Venous Drainage:** 
    *   Blood is drained from the peripheral cavernous spaces via a subtunical capillary plexus.
    *   **Emissary veins** arise from this plexus and pierce the tunica albuginea obliquely.
    *   These drain into the circumflex veins or directly into the deep dorsal vein of the penis (which eventually drains into the prostatic venous plexus).

## Mechanism of Erection
Penile erection is a purely neurovascular phenomenon dependent on the structural integrity of the corpora cavernosa:
1.  **Stimulation & Relaxation:** Sexual stimulation initiates a parasympathetic response (mediated largely by nitric oxide and cGMP), causing the smooth muscle trabeculae and the helicine arteries within the corpora cavernosa to relax.
2.  **Arterial Influx (Tumescence):** The helicine arteries uncoil, straighten, and dilate, pouring arterial blood rapidly into the cavernous spaces.
3.  **Veno-occlusive Mechanism (Erection):** As the cavernous spaces engorge and expand, they compress the emissary veins against the rigid, non-distensible outer layer of the tunica albuginea. Venous outflow is blocked, trapping blood within the corpora cavernosa under high pressure, maintaining the rigid erection.
4.  **Detumescence:** Post-ejaculation, sympathetic stimulation causes smooth muscle contraction, restricting arterial inflow, decompressing the emissary veins, and allowing venous blood to drain.

## Comparison of Penile Erectile Tissues

| Feature | Corpora Cavernosa | Corpus Spongiosum |
| :--- | :--- | :--- |
| **Position** | Paired, Dorsal | Single, Ventral |
| **Proximal Structure** | Forms the right and left crura | Forms the bulb of the penis |
| **Distal Structure** | Ends as blunt conical extremities | Expands to form the glans penis |
| **Muscle covering root** | Ischiocavernosus | Bulbospongiosus |
| **Traversed by Urethra?** | No | Yes (Spongy Urethra) |
| **Tunica Albuginea** | Very thick and dense | Thinner and more elastic |
| **Cavernous Spaces** | Variable (larger centrally) | Larger spaces overall |

**Mnemonic for the Corpora Cavernosa:**
Remember **C.C.C.C.**
**C**orpora **C**avernosa form the **C**rura and contain the **C**entral (Deep) artery.

> [!warning] Diagram Alert
> Transverse cross-section of the penis showing the two dorsal corpora cavernosa containing central deep arteries, the ventral corpus spongiosum containing the urethra, surrounded individually by the tunica albuginea and collectively by Buck's fascia.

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
