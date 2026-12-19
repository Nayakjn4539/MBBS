---
status: pending
tags: []
subject: Physiology
topic: Copulation Physiology
up: 1053
---

# Emission

### Definition of Emission
Emission is the physiological process defined as the emptying of the contents of the vas deferens into the prostatic urethra. It is the critical intermediate phase of the [[male sexual act]] that immediately precedes [[ejaculation]] (the propulsion of semen out of the male urethra). 

### Neurological Control
The process of emission is entirely a sympathetic response, governed by the [[Autonomic Nervous System|sympathetic nervous system]] originating from the spinal cord segments L1-L2. 

> **Mnemonic:** 
> To remember the autonomic control of the male sexual act, use **"Point and Shoot"**:
> *   **P**oint = **P**arasympathetic nervous system controls [[Erection]].
> *   **S**hoot = **S**ympathetic nervous system controls Emission and Ejaculation.

### Mechanism of Emission
The complex series of reflexes leading to emission follows a highly coordinated sequence:
1. **Stimulation:** Repeated tactile stimulation of the penis during coitus leads to intense reflex bursts of sympathetic stimulation.
2. **Peristaltic Contractions:** This sympathetic discharge causes strong peristaltic contractions in the thick muscularis layer of the vas deferens, propelling sperm forward.
3. **Glandular Contraction:** Simultaneously, the muscular coats of the [[Functional Anatomy of Male Reproductive Tract#Accessory Sex Glands|accessory sex glands]]—specifically the right and left [[seminal vesicles]] and the [[prostate gland]]—contract.
4. **Fluid Mixing:** The spermatozoa are expelled into the prostatic urethra where they mix with the secretions from the prostate gland and seminal vesicles to form complete semen.

> [!warning] Diagram Alert
> flowchart showing the sequence of neurological and mechanical events during emission, starting from sympathetic stimulation (L1-L2) to the pooling of semen in the prostatic urethra

### Integration of the Male Sexual Act

| Phase | Neurological Control | Main Physiological Event |
| :--- | :--- | :--- |
| **Erection** | Parasympathetic nervous system (S2-S4) | Vasodilation of penile arterioles and engorgement of erectile tissue. |
| **Emission** | Sympathetic nervous system (L1-L2) | Contraction of vas deferens and accessory sex glands; semen enters the [[urethra]]. |
| **Ejaculation** | Sympathetic nervous system and Somatic nervous system | Propulsion and deposition of [[seminal fluid]] into the female genital tract. |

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
