import { Component } from '@angular/core';

@Component({
  selector: 'app-root',
  templateUrl: './app.component.html',
  styleUrls: ['./app.component.css']
})
export class AppComponent {
  title = 'Angular LLM Frontend';
  prompt = '';
  response = '';

  callLLM() {
    if (!this.prompt) {
      this.response = 'Veuillez entrer un prompt.';
    } else {
      this.response = `Réponse simulée pour : "${this.prompt}"`;
    }
  }
}