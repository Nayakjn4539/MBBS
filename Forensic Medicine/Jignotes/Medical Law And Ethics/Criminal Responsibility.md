---
status: pending
tags: []
subject: Forensic Medicine
topic: Medical Law And Ethics
up: 20.2
Date: 2026-03-03
Time: 15:09
video link:
---
**Criminal Responsibility**

Responsibility, in the legal sense, means the liability of a person for their acts or omissions, and if these are against the law, their liability to be punished for them. The law presumes that every person is sane and responsible for their actions until the contrary is proven. 

For a criminal act to be legally established and punished, two main elements must be present:
*   **Actus reus**: The actual forbidden physical act or the guilty act causing harm.
*   **Mens rea** *(Guilty mind)*: The evil intention, knowledge, or criminal mind motivating the act.

A person cannot be held criminally responsible if they lack the *mens rea* to commit the crime. Criminal responsibility is evaluated under various specific conditions, such as age, mental health, and intoxication.

### Age and Criminal Responsibility
The criminal responsibility of a child depends on their age and mental maturity at the time of the incident:
*   **Under 7 years**: An act done by a child under seven years of age is *not* an offence. They hold absolute immunity and no criminal responsibility (**Section 82 IPC / Section 40 BNS**).
*   **Between 7 and 12 years**: A child in this age group is criminally responsible *only if* they have attained sufficient mental maturity and understanding to judge the nature and consequences of their conduct on that occasion (**Section 83 IPC / Section 41 BNS**). This maturity is presumed unless the defense proves otherwise.
*   **Above 12 years**: Every individual above 12 years of age is considered to have full criminal liability and is responsible for all acts committed by them.

### Insanity and Criminal Responsibility
A person may plead mental illness to avoid conviction, trial, or capital punishment. However, all mental disorders do not free a person from criminal responsibility. If mental illness affects only the emotions and the will, but not the cognitive (intellectual) faculties, the person is still held responsible for their acts.

*   **Section 84 IPC / Section 42 BNS**: "Nothing is an offence which is done by a person who, at the time of doing it, by reason of unsoundness of mind, is incapable of knowing the nature of the act, or that what he is doing is either wrong or contrary to the law".

Several tests and rules are utilized globally to determine the criminal responsibility of the insane:

1.  **McNaughten Rule (The Legal Test / Right or Wrong Test)**: This is the accepted legal test for insanity in India. An accused person is not legally responsible if it is clearly proved that at the time of committing the crime, they were suffering from a defect of reason due to a disease of the mind, such that they did not know the nature and quality of the act, or did not know that what they were doing was wrong.
2.  **Durham's Rule (1954)**: An accused person is not criminally responsible if their unlawful act was the product of a mental disease or mental defect.
3.  **Curren's Rule (1961)**: An accused is not criminally responsible if, at the time of committing the act, they did not have the capacity to regulate their conduct to the requirements of the law as a result of a mental disease or defect.
4.  **Irresistible Impulse Test**: An accused is not criminally responsible, even if they know the act is wrong, if they are incapable of restraining themselves from committing the act because the free agency of their will was destroyed by mental disease.
5.  **The American Law Institute (ALI) Test (1972)**: A person is not responsible if, at the time of the conduct, as a result of mental disease or defect, they lack adequate capacity either to appreciate the criminality (wrongfulness) of their conduct or to conform their conduct to the requirements of the law.
6.  **The Federal Rule (USA)**: An accused is not responsible if, at the time of the offence, as a result of severe mental disease or defect, they were unable to appreciate the nature, quality, or wrongfulness of their acts.

### Intoxication (Drunkenness) and Criminal Responsibility
*   **Involuntary Drunkenness**: An act done by a person who is incapable of knowing the nature of the act due to intoxication is *not* an offence, provided the intoxicating substance was administered to them without their knowledge or against their will (**Section 85 IPC / Section 43 BNS**).
*   **Voluntary Drunkenness**: An intoxicated person is fully criminally responsible if they voluntarily consumed the alcohol or drugs (**Section 86 IPC / Section 44 BNS**). Voluntary drunkenness is never an excuse for the commission of a crime. However, if chronic alcohol abuse leads to a state of acute insanity like *delirium tremens*, the person is legally insane and is not held responsible for illegal acts committed during that state.

### Other Psychiatric and Sleep States
*   **Automatism**: This involves complex, apparently purposeful behaviour occurring without conscious control. A person is generally not criminally responsible for acts done during post-traumatic automatism, twilight states, or epileptic automatism.
*   **Somnambulism (Sleepwalking) & Somnolentia (Sleep drunkenness)**: If a person suddenly aroused from deep sleep commits a crime due to confusion of the mind, or commits an act while sleepwalking, they are not criminally responsible for their acts.
*   **Delirium**: A delirious person is not legally responsible for criminal acts committed under the influence of delusions and hallucinations.
*   **Hypnotism**: A person committing a crime under hypnotism is usually considered criminally responsible, as it is believed they can still regulate their conduct. However, in cases of grave crimes, the *doctrine of diminished responsibility* might be applied.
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
