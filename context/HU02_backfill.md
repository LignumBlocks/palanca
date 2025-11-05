```gherkin
@critico @backfill
Feature: Envío de job de backfill
  Como usuario, quiero lanzar backfill de datos históricos para un símbolo y timeframe.

  Scenario: Crear job de backfill exitosamente
    Given que estoy autenticado en orquix.com/optimizer
      And seleccioné un símbolo y un timeframe válidos
    When envío el formulario para iniciar el backfill
    Then el sistema crea un job con un job_id
      And devuelve estado inicial "in_progress"
      And la interfaz muestra el job en la lista con estado "En progreso"

  Scenario: Visualizar estado de backfill
    Given existe un job_id de backfill "en progreso"
    When la interfaz consulta /optimizer/status/{job_id}
    Then recibo un estado entre {"in_progress","completed","error"}
      And si el estado es "completed" veo una notificación visual en la UI
```